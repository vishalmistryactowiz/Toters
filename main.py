from parser import read_data, parser
from db_config import create, insert_into_db

file_path = r"C:\Users\vishal.mistry\Downloads\toters_3680_-15753_-62974_1.html.gz"

table_name = "toters_products"

if __name__ == "__main__":
    
    all_data = read_data(file_path)

    raw_data = parser(all_data)

    # writes(raw_data)

    create(table_name)

    insert_into_db(table_name, raw_data)

    print(f"{len(raw_data)} rows inserted successfully")