import sqlite3
import json
import os


# =========================
# DATABASE LOCATION
# =========================

# Always use project root
BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


DATABASE = os.path.join(
    BASE_DIR,
    "reports.db"
)



# =========================
# CONNECTION
# =========================

def get_connection():

    print("========== DATABASE DEBUG ==========")
    print("DATABASE PATH:")
    print(DATABASE)

    print("DATABASE EXISTS:")
    print(os.path.exists(DATABASE))


    os.makedirs(
        BASE_DIR,
        exist_ok=True
    )


    return sqlite3.connect(
        DATABASE,
        timeout=30
    )



# =========================
# CREATE TABLES
# =========================

def create_tables():

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales_reports (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        business_date TEXT NOT NULL,

        store TEXT NOT NULL,

        data TEXT NOT NULL,

        UNIQUE(
            business_date,
            store
        )

    )
    """)


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS labor_reports (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        business_date TEXT NOT NULL,

        store TEXT NOT NULL,

        data TEXT NOT NULL,

        UNIQUE(
            business_date,
            store
        )

    )
    """)


    conn.commit()
    conn.close()


    print("Database tables ready")



# =========================
# SAVE SALES
# =========================

def save_sales(
    business_date,
    store,
    data
):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO sales_reports
        (
            business_date,
            store,
            data
        )

        VALUES (?, ?, ?)

        ON CONFLICT(
            business_date,
            store
        )

        DO UPDATE SET

            data = excluded.data

        """,

        (
            business_date,
            store,
            json.dumps(data)
        )
    )


    conn.commit()
    conn.close()



# =========================
# SAVE LABOR
# =========================

def save_labor(
    business_date,
    store,
    data
):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO labor_reports
        (
            business_date,
            store,
            data
        )

        VALUES (?, ?, ?)

        ON CONFLICT(
            business_date,
            store
        )

        DO UPDATE SET

            data = excluded.data

        """,

        (
            business_date,
            store,
            json.dumps(data)
        )
    )


    conn.commit()
    conn.close()



# =========================
# CLEAN DUPLICATES
# =========================

def remove_duplicates():

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute("""
    DELETE FROM sales_reports

    WHERE id NOT IN (

        SELECT MIN(id)

        FROM sales_reports

        GROUP BY
            business_date,
            store

    )
    """)


    cursor.execute("""
    DELETE FROM labor_reports

    WHERE id NOT IN (

        SELECT MIN(id)

        FROM labor_reports

        GROUP BY
            business_date,
            store

    )
    """)


    conn.commit()
    conn.close()


    print("Duplicates removed")