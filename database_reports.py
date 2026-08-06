import sqlite3
import json
import os


# =========================
# DATABASE LOCATION
# =========================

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

    print("========== DATABASE REPORTS DEBUG ==========")
    print("DATABASE PATH:")
    print(DATABASE)

    print("EXISTS:")
    print(os.path.exists(DATABASE))

    return sqlite3.connect(
        DATABASE,
        timeout=30
    )



# =========================
# SALES REPORTS
# =========================

def get_sales_from_database(
    business_date
):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT store, data
        FROM sales_reports
        WHERE business_date = ?
        """,
        (business_date,)
    )


    rows = cursor.fetchall()

    conn.close()


    reports = []


    for store, data in rows:

        report = json.loads(data)


        reports.append({

            "store": store,

            "revenue": report.get(
                "total_revenue",
                0
            ),

            "orders": report.get(
                "orders",
                0
            ),

            "average_ticket": report.get(
                "average_ticket",
                0
            )

        })


    reports.sort(
        key=lambda x: x["revenue"],
        reverse=True
    )


    return reports



# =========================
# LABOR REPORTS
# =========================

def get_labor_from_database(
    business_date
):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT store, data
        FROM labor_reports
        WHERE business_date = ?
        """,
        (business_date,)
    )


    rows = cursor.fetchall()

    conn.close()


    reports = []


    for store, data in rows:

        labor = json.loads(data)


        total_hours = sum(
            (employee.get("regular_hours") or 0)
            +
            (employee.get("overtime_hours") or 0)
            for employee in labor
        )


        overtime = sum(
            employee.get("overtime_hours") or 0
            for employee in labor
        )


        reports.append({

            "store": store,

            "labor_hours": round(
                total_hours,
                2
            ),

            "overtime_hours": round(
                overtime,
                2
            )

        })


    return reports