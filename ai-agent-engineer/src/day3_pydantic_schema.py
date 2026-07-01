from pydantic import BaseModel

class TableSchema(BaseModel):
    table_name: str
    columns: list[str]
    primary_key: str


def main():
    table_names = ["customers","orders","products",123]
    
    table_columns = {
        "customers":["id","name","email"],
        "orders":["id","customer_id","amount"],
        "products":["id","name","price"],
        123:"wrong"
    }
    
    table_keys = {
        "customers":"id",
        "orders":"id",
        "products":"id",
        123:1
    }

    database_schemas = []

    for table in table_names:
        try:
            database_schemas.append(TableSchema(
                table_name=table, columns=table_columns.get(table), primary_key=table_keys.get(table)
            ))
        except Exception as e:
            print(e)

    for schema in database_schemas:
        print(schema.model_dump_json())

if __name__=="__main__":
    main()