import sqlite3
import json
import os



# =========================
# DATABASE
# =========================

DATABASE = os.path.join(

    os.path.dirname(os.path.dirname(__file__)),

    "reports.db"

)





def get_connection():

    return sqlite3.connect(
        DATABASE
    )





# =========================
# SALES DATA
# =========================

def get_store_sales(

    store,

    business_date

):


    conn = get_connection()

    cursor = conn.cursor()



    cursor.execute(

        """
        SELECT data

        FROM sales_reports

        WHERE store = ?

        AND business_date = ?

        """,

        (

            store,

            business_date

        )

    )



    result = cursor.fetchone()


    conn.close()



    if not result:

        return {

            "error":
            "Sales data not found"

        }



    return json.loads(

        result[0]

    )







# =========================
# LABOR DATA
# =========================

def get_store_labor(

    store,

    business_date

):


    conn = get_connection()

    cursor = conn.cursor()



    cursor.execute(

        """
        SELECT data

        FROM labor_reports

        WHERE store = ?

        AND business_date = ?

        """,

        (

            store,

            business_date

        )

    )



    result = cursor.fetchone()


    conn.close()



    if not result:

        return {

            "error":
            "Labor data not found"

        }



    employees = json.loads(

        result[0]

    )



    total_hours = 0

    overtime_hours = 0

    labor_cost = 0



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



        total_hours += (

            regular + overtime

        )


        overtime_hours += overtime


        labor_cost += (

            (regular + overtime)

            *

            wage

        )





    return {


        "labor_hours":

        round(

            total_hours,

            2

        ),



        "overtime_hours":

        round(

            overtime_hours,

            2

        ),



        "labor_cost":

        round(

            labor_cost,

            2

        )

    }







# =========================
# COMPLETE STORE SUMMARY
# =========================

def get_store_summary(

    store,

    business_date

):


    sales = get_store_sales(

        store,

        business_date

    )


    labor = get_store_labor(

        store,

        business_date

    )



    return {


        "store":

        store,



        "business_date":

        business_date,



        "sales":

        sales,



        "labor":

        labor

    }







# =========================
# ALL STORES
# =========================

def get_all_store_sales(

    business_date

):


    conn = get_connection()

    cursor = conn.cursor()



    cursor.execute(

        """
        SELECT store,data

        FROM sales_reports

        WHERE business_date = ?

        """,

        (

            business_date,

        )

    )



    rows = cursor.fetchall()


    conn.close()



    results = []



    for row in rows:


        results.append({

            "store":

            row[0],


            "sales":

            json.loads(row[1])

        })



    return results