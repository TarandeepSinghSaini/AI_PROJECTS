class database_table:
    def __init__(self, table_name: str, column_list: list[str]):
        self.table_name = table_name
        self.column_list = column_list

    def describe(self) -> str:
        output = f'Table: {self.table_name}\n'
        output += 'Columns:\n'
        for column in self.column_list:
            output += f'- {column}\n'
        return output

def main():
    print("Database Metadata")
    print()
    tables = ['customers', 'orders', 'products']
    
    table_columns={
    "customers": ["id", "name", "email"],
    "orders": ["id", "customer_id", "amount"],
    "products": ["id", "name", "price"]
    }
    database_table_list = []

    for table in tables:
        columns = table_columns.get(table)
        db_table = database_table(table,columns)
        database_table_list.append(db_table)

    for db_table in database_table_list:
        print(db_table.describe())


if __name__ == "__main__":
    main()

