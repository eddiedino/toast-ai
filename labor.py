from employees import get_employees
import requests
from dotenv import load_dotenv
from auth import get_access_token

load_dotenv()

BASE_URL = "https://ws-api.toasttab.com/labor/v1/timeEntries"


def get_labor_report(business_date, restaurant_guid):

    print("========== GET LABOR ==========")

    try:

        token = get_access_token()

        print("✅ Got access token")


        headers = {
            "Authorization": f"Bearer {token}",
            "Toast-Restaurant-External-ID": restaurant_guid,
            "Accept": "application/json"
        }


        params = {
            "startDate": f"{business_date}T00:00:00.000-0000",
            "endDate": f"{business_date}T23:59:59.999-0000"
        }


        print("Restaurant:", restaurant_guid)
        print("Date:", business_date)


        response = requests.get(
            BASE_URL,
            headers=headers,
            params=params,
            timeout=30
        )


        print(
            "Labor Status:",
            response.status_code
        )


        if response.status_code != 200:
            print("========== LABOR ERROR ==========")
            print(response.text)


        response.raise_for_status()


        data = response.json()


        employees = get_employees()


        labor_report = []


        for entry in data:

            employee_guid = (
                entry.get("employeeReference", {})
                .get("guid")
            )


            labor_report.append({

                "employee": employees.get(
                    employee_guid,
                    "Unknown Employee"
                ),

                "employee_guid": employee_guid,

                "clock_in": entry.get(
                    "inDate"
                ),

                "clock_out": entry.get(
                    "outDate"
                ),

                "regular_hours": entry.get(
                    "regularHours",
                    0
                ),

                "overtime_hours": entry.get(
                    "overtimeHours",
                    0
                ),

                "hourly_wage": entry.get(
                    "hourlyWage",
                    0
                ),

                "cash_sales": entry.get(
                    "cashSales",
                    0
                ),

                "card_sales": entry.get(
                    "nonCashSales",
                    0
                )

            })


        total_hours = sum(
            (employee["regular_hours"] or 0) +
            (employee["overtime_hours"] or 0)
            for employee in labor_report
        )


        overtime_hours = sum(
            employee["overtime_hours"] or 0
            for employee in labor_report
        )


        print(
            f"Labor entries loaded: {len(labor_report)}"
        )

        print(
            f"Total hours: {round(total_hours,2)}"
        )


        return labor_report


    except Exception as e:

        print(
            "Labor failed:",
            str(e)
        )

        return []