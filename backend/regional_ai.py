import sqlite3
import os
import json


BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

PROJECT_DIR = os.path.dirname(
    BASE_DIR
)

DB_PATH = os.path.join(
    PROJECT_DIR,
    "reports.db"
)



def get_all_stores_data(
    business_date="2026-07-27"
):


    conn = sqlite3.connect(
        DB_PATH
    )

    cursor = conn.cursor()


    # SALES

    cursor.execute(
        """
        SELECT store, data
        FROM sales_reports
        WHERE business_date = ?
        """,
        (business_date,)
    )

    sales_rows = cursor.fetchall()



    # LABOR

    cursor.execute(
        """
        SELECT store, data
        FROM labor_reports
        WHERE business_date = ?
        """,
        (business_date,)
    )

    labor_rows = cursor.fetchall()


    conn.close()



    stores = []



    for store, sales_json in sales_rows:


        sales = json.loads(
            sales_json
        )


        labor_hours = 0
        overtime_hours = 0
        labor_cost = 0



        # FIND LABOR

        for labor_store, labor_json in labor_rows:


            if labor_store == store:


                employees = json.loads(
                    labor_json
                )


                if isinstance(employees, list):


                    for employee in employees:


                        regular = employee.get(
                            "regular_hours",
                            0
                        ) or 0


                        overtime = employee.get(
                            "overtime_hours",
                            0
                        ) or 0


                        wage = employee.get(
                            "hourly_wage",
                            0
                        ) or 0



                        labor_hours += (
                            regular + overtime
                        )


                        overtime_hours += overtime


                        labor_cost += (
                            (regular + overtime)
                            *
                            wage
                        )


                break




        stores.append({

            "store": store,


            "revenue": sales.get(
                "total_revenue",
                0
            ),


            "orders": sales.get(
                "orders",
                0
            ),


            "average_ticket": sales.get(
                "average_ticket",
                0
            ),


            "labor_hours": round(
                labor_hours,
                2
            ),


            "overtime_hours": round(
                overtime_hours,
                2
            ),


            "labor_cost": round(
                labor_cost,
                2
            )

        })



    return {

        "business_date": business_date,

        "total_stores": len(stores),

        "stores": stores

    }