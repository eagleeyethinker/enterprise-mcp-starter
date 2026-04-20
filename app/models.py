from typing import Literal
from pydantic import BaseModel, Field


class SupportCaseRequest(BaseModel):
    customer_id: str = Field(min_length=1)
    issue: str = Field(min_length=5, max_length=500)
    severity: Literal["low", "medium", "high", "critical"]


class RefundRequest(BaseModel):
    customer_id: str = Field(min_length=1)
    amount: float = Field(gt=0)
    reason: str = Field(min_length=5, max_length=500)
