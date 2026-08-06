from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timedelta
from demo_ai import demo_regional_ai
from report_generator import create_report
from fastapi.responses import FileResponse

from claude_ai import (
    ask_claude,
    ask_regional_claude
)

from regional_ai import (
    get_all_stores_data
)

from toast_tools import (
    get_store_summary
)

import sys
import os



# =========================
# PATHS
# =========================

BACKEND_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

PROJECT_DIR = os.path.dirname(
    BACKEND_DIR
)


sys.path.insert(0, BACKEND_DIR)
sys.path.insert(1, PROJECT_DIR)



# =========================
# IMPORTS
# =========================

from regional_dashboard import get_regional_dashboard
from compare_dates import get_compare_report
from report_delivery import send_regional_report

import auth

from auth import (
    create_users_table,
    authenticate_user
)





# =========================
# APP
# =========================

app = FastAPI(
    title="Toast AI Dashboard API"
)





# =========================
# CORS
# =========================

app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]

)





# =========================
# STARTUP
# =========================

@app.on_event("startup")
def startup():

    print("======================")
    print("AUTH MODULE:")
    print(auth.__file__)
    print("======================")


    create_users_table()


    print("✅ Users database ready")





# =========================
# HOME
# =========================

@app.get("/")
def home():

    return {
        "status": "Toast AI API Running"
    }





# =========================
# LOGIN
# =========================

@app.post("/login")
def login(

    username: str,

    password: str

):

    user = authenticate_user(
        username,
        password
    )


    print("======================")
    print("LOGIN:")
    print(user)
    print("======================")


    if not user:

        return {

            "success": False,

            "message":
            "Invalid username or password"

        }



    return {

        "success": True,

        "user": user

    }





# =========================
# DASHBOARD
# =========================

@app.get("/dashboard/{business_date}/{username}")
def dashboard(

    business_date: str,

    username: str

):


    current = datetime.strptime(

        business_date,

        "%Y-%m-%d"

    )


    previous = current - timedelta(days=1)


    previous_date = previous.strftime(

        "%Y-%m-%d"

    )



    data = get_regional_dashboard(

        business_date,

        previous_date

    )





    # =========================
    # FIND USER
    # =========================

    conn = auth.get_connection()

    cursor = conn.cursor()


    cursor.execute(

        """
        SELECT role,store
        FROM users
        WHERE username = ?
        """,

        (username,)

    )


    user = cursor.fetchone()


    conn.close()





    # =========================
    # MANAGER FILTER
    # =========================

    if user:


        role = user[0]

        assigned_store = user[1]



        if role == "manager":



            print("======================")
            print("MANAGER:")
            print(assigned_store)
            print("======================")



            city = (

                assigned_store

                .split("-")[1]

                .strip()

                .lower()

            )



            all_stores = data.get(

                "all_stores",

                []

            )



            filtered_stores = [

                store

                for store in all_stores

                if city in store["store"].lower()

            ]



            print("======================")
            print("MATCHED:")
            print(filtered_stores)
            print("======================")





            data["top_stores"] = filtered_stores



            data["store_health"] = [

                s

                for s in data["store_health"]

                if city in s["store"].lower()

            ]



            data["best_efficiency"] = [

                s

                for s in data["best_efficiency"]

                if city in s["store"].lower()

            ]





            # =========================
            # MANAGER SCORECARD
            # =========================

            if filtered_stores:


                store = filtered_stores[0]



                data["regional_scorecard"]["revenue"] = store.get(
                    "revenue",
                    0
                )


                data["regional_scorecard"]["average_ticket"] = store.get(
                    "average_ticket",
                    0
                )


                data["regional_scorecard"]["labor_hours"] = store.get(
                    "labor_hours",
                    0
                )


                data["regional_scorecard"]["overtime_hours"] = store.get(
                    "overtime_hours",
                    0
                )


                data["regional_scorecard"]["stores"] = 1





                # =========================
                # MANAGER AI BRIEFING
                # =========================

                data["executive_summary"] = f"""
MANAGER BRIEFING - {business_date}


STORE:

{store["store"]}



PERFORMANCE:


Revenue:

${store["revenue"]:,.2f}



Orders:

{store["orders"]}



Average Ticket:

${store["average_ticket"]:.2f}



Labor Hours:

{store["labor_hours"]}



Overtime:

{store["overtime_hours"]} hrs





AI FOCUS:



"""


                if store["overtime_hours"] >= 8:

                    data["executive_summary"] += (

                        f"⚠ High overtime detected: "
                        f"{store['overtime_hours']} hours. "
                        "Review scheduling and shift overlap.\n\n"

                    )



                if store["average_ticket"] < 25:

                    data["executive_summary"] += (

                        f"⚠ Average ticket opportunity: "
                        f"${store['average_ticket']:.2f}. "
                        "Coach add-ons, drinks, and combo sales.\n\n"

                    )



                if store["revenue_per_labor_hour"] >= 70:

                    data["executive_summary"] += (

                        "✅ Strong labor efficiency. "
                        "Maintain current staffing strategy.\n"

                    )



    return data





# =========================
# COMPARE
# =========================

@app.get("/compare/{current_date}/{previous_date}")
def compare_dates(

    current_date: str,

    previous_date: str

):

    return get_compare_report(

        previous_date,

        current_date

    )





# =========================
# SEND REPORT
# =========================

@app.post("/send-report")
def send_report(

    business_date: str,

    previous_date: str,

    recipient: str

):


    result = send_regional_report(

        business_date,

        previous_date,

        recipient

    )


    return {

        "status": "sent",

        "result": result

    }



# =========================
# ASK TOAST AI
# =========================

@app.post("/ask-ai")
def ask_ai(

    username: str,

    question: str,

    business_date: str = "2026-07-27"

):


    conn = auth.get_connection()

    cursor = conn.cursor()



    cursor.execute(

        """
        SELECT username,role,store
        FROM users
        WHERE username = ?
        """,

        (username,)

    )


    user = cursor.fetchone()


    conn.close()



    if not user:

        return {

            "error": "User not found"

        }



    user_data = {

        "username": user[0],

        "role": user[1],

        "store": user[2]

    }


    # =========================
    # GET TOAST DATA
    # =========================

    if user_data["store"].lower() == "all":

        store_data = {

            "store": "Regional All Stores",

            "sales": {},

            "labor": {}

        }


    else:

        store_data = get_store_summary(

            user_data["store"],

            business_date

        )



    # =========================
    # AI ANALYSIS
    # =========================

    answer = ask_claude(

        question,

        store_data

    )



    return {


        "store":

        user_data["store"],


        "toast_data":

        store_data,


        "answer":

        answer

    }




# =========================
# TEST CLAUDE
# =========================

@app.post("/test-ai")
def test_ai():


    store_data = get_store_summary(

        "Tacos La Villa - Fresno - 1904 W Olive Ave",

        "2026-07-27"

    )



    answer = ask_claude(

        "Analyze this store performance. What should the manager focus on today?",

        store_data

    )



    return {


        "data":

        store_data,


        "answer":

        answer

    }

# =========================
# REGIONAL AI
# =========================

@app.post("/ask-regional-ai")
def ask_regional_ai(

    question: str,

    business_date: str = "2026-07-27"

):


    print("======================")
    print("REGIONAL AI REQUEST")
    print(question)
    print("======================")


    store_data = get_all_stores_data(
        business_date
    )


    print("======================")
    print("STORES SENT TO REGIONAL AI")
    print(store_data["total_stores"])
    print("======================")

    answer = ask_regional_claude(
    question,
    store_data
)


    return {


        "question": question,


        "business_date": business_date,


        "total_stores": store_data["total_stores"],

        "data": store_data,

        "answer": answer

    }

 # =========================
# GENERATE PDF REPORT
# =========================

from report_generator import create_report


@app.post("/generate-report")
def generate_report_endpoint(

    business_date: str = "2026-07-27"

):

    store_data = get_all_stores_data(
        business_date
    )


    stores = store_data["stores"]
    if not stores:
        return {
        "status": "error",
        "message": f"No data available for {business_date}"
    }

    priority = sorted(
        stores,
        key=lambda x: x["overtime_hours"],
        reverse=True
    )[0]


    top = sorted(
        stores,
        key=lambda x: x["revenue"],
        reverse=True
    )[0]


    opportunity = sorted(
        stores,
        key=lambda x: x["average_ticket"]
    )[0]


    filename = "toast_ai_report.pdf"


    create_report(

    filename,

    priority,

    top,

    opportunity

    )   

    return {

        "status": "success",

        "file": filename

    }   
    # =========================
# DOWNLOAD PDF REPORT
# =========================

@app.get("/download-report")
def download_report():

    file_path = "toast_ai_report.pdf"

    return FileResponse(
        path=file_path,
        filename="Toast_AI_Executive_Report.pdf",
        media_type="application/pdf"
    )

