from pydantic import BaseModel
from typing import Optional

class ClaimSchema(BaseModel):
    customer_name: Optional[str]
    policy_number: Optional[str]
    claim_amount: Optional[float]
    date: Optional[str]
