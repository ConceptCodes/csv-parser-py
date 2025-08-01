from pydantic import BaseModel, Field, field_validator
from typing import Optional, Dict, Any, List


class CSV(BaseModel):
    headers: list[str] = Field(description="headers", default=[])
    row_count: int = Field(description="row_count", default=0)
    rows: list[list[str]] = Field(description="data", default=[])

    @field_validator("headers")
    def validate_headers(cls, v):
        if not all(header.strip() for header in v):
            raise ValueError("Headers cannot be empty or whitespace-only")
        return v

    @field_validator("rows")
    def validate_rows_consistency(cls, v, values):
        if "headers" in values and v:
            expected_cols = len(values["headers"])
            for i, row in enumerate(v):
                if len(row) != expected_cols:
                    raise ValueError(
                        f"Row {i+1} has {len(row)} columns, expected {expected_cols}"
                    )
        return v

    def to_dict(self) -> Dict[str, Any]:
        return {
            "headers": self.headers,
            "row_count": self.row_count,
            "data": [dict(zip(self.headers, row)) for row in self.rows],
        }

    def get_column(self, column_name: str) -> List[str]:
        if column_name not in self.headers:
            raise ValueError(f"Column '{column_name}' not found")

        col_index = self.headers.index(column_name)
        return [row[col_index] for row in self.rows if len(row) > col_index]
