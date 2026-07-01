from pydantic import BaseModel

class TableSchema(BaseModel):
    table_name: str
    columns: list[str]
    primary_key: str

customer_table = TableSchema(
    table_name="customers",
    columns=["id", "name", "email"],
    primary_key="id"
)

print(customer_table)
