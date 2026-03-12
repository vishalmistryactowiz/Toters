import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="toters"
    )

def create(table_name: str):
    q = f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            product_id INT NOT NULL,
            product_name VARCHAR(200),
            category_id INT,
            product_img TEXT,
            measurement_value VARCHAR(50),
            price DECIMAL(10,2),
            price_usd DECIMAL(10,2),
            store_itemid INT,
            store_id INT,
            stock_level INT,
            is_avaiable BOOLEAN,
            currency VARCHAR(10)
        )
    """
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(q)
    conn.commit()
    cursor.close()

def insert_into_db(table_name: str, rows: list[dict]):
    cols = ",".join(list(rows[0].keys()))
    vals = ",".join(['%s'] * len(rows[0].keys()))
    q = f"INSERT IGNORE INTO {table_name} ({cols}) VALUES ({vals})"
    conn = get_connection()
    cursor = conn.cursor()
    cursor.executemany(q, [tuple(r.values()) for r in rows])
    conn.commit()