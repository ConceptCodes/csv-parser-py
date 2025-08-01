from pydantic import BaseModel, Field


class CSV(BaseModel):
    headers: list[str] = Field(description="headers", default=[])
    row_count: int = Field(description="row_count", default=0)
    rows: list[list[str]] = Field(description="data", default=[])
