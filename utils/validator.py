from schema import ClaimSchema

def validate_claim(data: dict):
    return ClaimSchema(**data)
