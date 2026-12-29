# 📊 AI Due Diligence Copilot

A RAG application that reads company documents and produces source-backed risk assessments, growth opportunities and executive summaries.

## Pipeline
`Documents → chunks → BM25 + embeddings → rank fusion → cross-encoder reranking → cited report`

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```
Requires Python 3.10+. For written reports, set `ANTHROPIC_API_KEY` (a paid API). Without it, the app shows the retrieved evidence only.

macOS/Linux: `export ANTHROPIC_API_KEY=your-key`
Windows (cmd): `set ANTHROPIC_API_KEY=your-key`

## Test
```bash
python -m unittest discover -v
```

## Limitations
- No OCR for scanned PDFs, and PDF tables may extract poorly
- Citation numbers are checked, but not whether each source supports the claim
- With a key set, retrieved text is sent to the API, so avoid confidential files
- Not financial advice

## License
MIT
