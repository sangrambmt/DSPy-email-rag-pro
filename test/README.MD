# Run individual tests
python test\test_api.py
python test\load_sample_data.py
python test\test_document_formats.py
python test\test_chunking.py
python test\test_full_pipeline.py
python test\test_edge_cases.py

# Run all tests
python test\run_all_tests.py

## DSPy Evaluation
python test\test_dspy_pipeline.py
python eval\run_eval.py
python eval\compare_rag_vs_dspy.py