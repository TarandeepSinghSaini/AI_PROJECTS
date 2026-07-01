from pydantic import BaseModel, Field, ValidationError
from typing import Optional

class Column(BaseModel):
    column_name:str 
    data_type:str
    nullable:Optional[bool] = True

class TableSchema(BaseModel):
    table_name:str = Field(max_length=15)
    columns:list[Column]
    primary_key:Column
    description: Optional[str] = "TBA"

customer_column_1 = Column( column_name="id", data_type="INTEGER")
customer_column_2 = Column( column_name="name", data_type="VARCHAR")
customer_column_3 = Column( column_name="email", data_type="VARCHAR")

customer_table = TableSchema(
    table_name= "customer",
    columns= [customer_column_1, customer_column_2, customer_column_3],
    primary_key=customer_column_1,
    description="Customer Table for day to day customer details"
)

order_column_1 = Column( column_name="id", data_type="INTEGER")
order_column_2 = Column( column_name="customer_id", data_type="INTEGER")
order_column_3 = Column( column_name="amount", data_type="DECIMAL")

order_table = TableSchema(
    table_name= "order",
    columns= [order_column_1, order_column_2, order_column_3],
    primary_key=order_column_1
)


try:
    customer_table_long = TableSchema(
        table_name= "customer123456789101112131415",
        columns= [customer_column_1, customer_column_2, customer_column_3],
        primary_key=customer_column_1,
        description=True
    )
except ValidationError as e:
    print(e)

print(customer_table.model_dump())
print(customer_table.model_dump_json(indent=2))
print(TableSchema.model_json_schema())