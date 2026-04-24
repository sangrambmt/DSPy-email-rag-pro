import time
import os
import json
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from app.config import settings
from app.embed import add_chunks, delete_by_file
from app.chunk import chunk_text
from app.extractors import extract_text

EMAIL_DIR = settings.EMAIL_DIR
STATE_FILE = settings.STATE_FILE

SUPPORTED_EXTENSIONS = {'.txt', '.docx', '.pdf', '.pptx', '.ppt'}


def load_state():
    if not os.path.exists(STATE_FILE):
        return {}
    with open(STATE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_state(state):
    os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)


def is_supported_file(path):
    ext = os.path.splitext(path)[1].lower()
    return ext in SUPPORTED_EXTENSIONS


def get_file_timestamp(path):
    return os.path.getmtime(path)


def index_file(path):
    file_name = os.path.basename(path)
    state = load_state()

    current_ts = get_file_timestamp(path)

    # --- freshness check ---
    if file_name in state and state[file_name] == current_ts:
        return

    print(f"Indexing: {file_name}")

    text = extract_text(path)

    if not text.strip():
        print(f"No text extracted from: {file_name}")
        return

    # --- delete old chunks (freshness) ---
    delete_by_file(file_name)

    # --- chunk with metadata ---
    chunks = chunk_text(
        text=text,
        file_name=file_name,
        source="email"
    )

    # --- store in vector DB ---
    add_chunks(chunks)

    # --- update state ---
    state[file_name] = current_ts
    save_state(state)

    print(f"Indexed: {file_name} ({len(chunks)} chunks)")


def scan_existing():
    if not os.path.exists(EMAIL_DIR):
        return

    for filename in os.listdir(EMAIL_DIR):
        path = os.path.join(EMAIL_DIR, filename)
        if os.path.isfile(path) and is_supported_file(path):
            try:
                index_file(path)
            except Exception as e:
                print(f"Error indexing {filename}: {e}")


class Handler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        if is_supported_file(event.src_path):
            time.sleep(1)
            try:
                index_file(event.src_path)
            except Exception as e:
                print(f"Error indexing {event.src_path}: {e}")

    def on_modified(self, event):
        if event.is_directory:
            return
        if is_supported_file(event.src_path):
            time.sleep(1)
            try:
                index_file(event.src_path)
            except Exception as e:
                print(f"Error updating {event.src_path}: {e}")


if __name__ == "__main__":
    os.makedirs(EMAIL_DIR, exist_ok=True)

    print("Scanning existing files...")
    scan_existing()

    print("Watching folder:", EMAIL_DIR)
    print("Supported formats:", ", ".join(SUPPORTED_EXTENSIONS))

    observer = Observer()
    observer.schedule(Handler(), EMAIL_DIR, recursive=False)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()