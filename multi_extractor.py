import re
from extractor import extract_claim

def is_complete(claim: dict):
    """
    Returns True only if ALL fields are present (not None)
    """
    return all([
        claim.get("customer_name") is not None,
        claim.get("policy_number") is not None,
        claim.get("claim_amount") is not None,
        claim.get("date") is not None
    ])

def extract_multiple_claims(text: str):
    # Split on separators like ---
    blocks = re.split(r"\n\s*---+\s*\n", text)

    results = []

    for block in blocks:
        block = block.strip()
        if len(block) < 20:
            continue

        try:
            claim_obj = extract_claim(block)

            claim = {
                "customer_name": claim_obj.customer_name,
                "policy_number": claim_obj.policy_number,
                "claim_amount": claim_obj.claim_amount,
                "date": claim_obj.date
            }

            # ✅ KEEP ONLY FULL DETAILS
            if is_complete(claim):
                results.append(claim)

        except:
            continue

    return results
