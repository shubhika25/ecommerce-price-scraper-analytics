# load_to_sql.py

import pyodbc
from config.configuration import CONN_STR


def get_conn():
    """Create and return a new DB connection."""
    return pyodbc.connect(CONN_STR)


def add_product(product_name, product_url):
    conn = get_conn()
    cur = conn.cursor()

    try:
        # 1. Check duplicate product_url
        cur.execute(
            "SELECT product_id FROM product_master WHERE product_url = ?",
            (product_url,)
        )
        row = cur.fetchone()

        if row:
            print("Already exists → ID:", row[0])
            return int(row[0])

        print("Inserting:", product_name, product_url)

        # 2. Insert safely and return new product_id
        cur.execute(
            """
            INSERT INTO product_master (product_name, product_url)
            OUTPUT INSERTED.product_id
            VALUES (?, ?)
            """,
            (product_name, product_url)
        )

        id_row = cur.fetchone()

        if not id_row or id_row[0] is None:
            raise RuntimeError("Insert failed: OUTPUT returned NULL")

        new_id = int(id_row[0])
        conn.commit()

        return new_id

    except Exception as e:
        conn.rollback()
        print("SQL ERROR:", e)
        raise

    finally:
        cur.close()
        conn.close()


def store_price(product_id, source, price, availability=None, rating=None):
    conn = get_conn()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO price_history
            (product_id, source, price, availability, rating)
            VALUES (?, ?, ?, ?, ?)
            """,
            (product_id, source, price, availability, rating)
        )

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


def get_all_products():
    conn = get_conn()
    cur = conn.cursor()

    try:
        cur.execute(
            "SELECT product_id, product_name, product_url FROM product_master"
        )
        return cur.fetchall()

    finally:
        conn.close()
