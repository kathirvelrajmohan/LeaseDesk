from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

MAX_TERM_MONTHS = 84  # 7 years


class LeaseQuote(BaseModel):
    """A validated lease quote extracted from a customer's email or document."""

    model_config = ConfigDict(str_strip_whitespace=True)

    customer_name: str = Field(min_length=1)
    monthly_payment: Decimal = Field(gt=0)
    term_months: int = Field(ge=1, le=MAX_TERM_MONTHS)
