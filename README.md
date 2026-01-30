Insurance Claim Extraction – GenAI App

Features:

- Extracts structured claim data from emails & PDFs
- Always returns valid JSON
- Handles missing fields as null
- Schema-validated output

Run:
pip install -r requirements.txt
uvicorn app:app --reload
