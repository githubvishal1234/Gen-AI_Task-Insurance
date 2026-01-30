import re
from utils.validator import validate_claim

def extract_claim(text: str):
    result = {
        "customer_name": None,
        "policy_number": None,
        "claim_amount": None,
        "date": None
    }

    patterns = {
        "customer_name": r"(Customer Name|Name|Customer)\s*[:\-]\s*(.+)",
        "policy_number": r"(Policy Number|Policy No|Policy ID)\s*[:\-]\s*([A-Z0-9\-]+)",
        "claim_amount": r"(Claim Amount|Amount Claimed)\s*[:\-]?\s*(Rs\.?\s*)?([\d,]+)",
        "date": r"(Date|Date of Incident|Date of Claim)\s*[:\-]\s*([\d\-\/A-Za-z]+)"
    }

    for field, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            value = match.groups()[-1]

            if field == "claim_amount":
                value = float(value.replace(",", ""))
            else:
                value = value.strip()

            result[field] = value

    return validate_claim(result)
