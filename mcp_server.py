import os
import sys


# =========================
# FORCE PROJECT DIRECTORY
# =========================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

os.chdir(BASE_DIR)

if BASE_DIR not in sys.path:
    sys.path.insert(
        0,
        BASE_DIR
    )


print("========== MCP DEBUG ==========")
print("CURRENT DIRECTORY:")
print(os.getcwd())

print("SERVER FILE:")
print(os.path.abspath(__file__))

print("PROJECT FOLDER:")
print(BASE_DIR)



# =========================
# IMPORTS
# =========================

from fastmcp import FastMCP


# Reports
from sales import get_sales_report
from labor import get_labor_report
from manager_briefing import get_manager_briefing
from compare_dates import get_compare_report
from menu_analysis import get_menu_analysis
from hourly_sales import get_hourly_sales
from forecast import get_forecast
from weekly_report import get_weekly_report


# Regional
from database_regional_report import get_database_regional_report
from regional_labor_report import get_regional_labor_report
from regional_manager_briefing import get_regional_manager_briefing
from regional_dashboard import get_regional_dashboard
from regional_sync import sync_region


# AI
from daily_briefing import get_daily_briefing
from executive_briefing import get_executive_briefing
from executive_summary import get_executive_summary


# Analytics
from trend_analysis import get_trend_analysis


# Formatter
from regional_report_formatter import format_regional_dashboard


# PDF + EMAIL
from report_delivery import send_regional_report



# =========================
# MCP SERVER
# =========================

mcp = FastMCP("Toast AI")



# =========================
# SALES
# =========================

@mcp.tool
def sales_report(business_date: str):

    print("Sales tool called!")

    return get_sales_report(
        business_date
    )



# =========================
# LABOR
# =========================

@mcp.tool
def labor_report(business_date: str):

    print("Labor tool called!")

    return get_labor_report(
        business_date
    )



@mcp.tool
def regional_labor_report(business_date: str):

    print("Regional labor called!")

    return get_regional_labor_report(
        business_date
    )



# =========================
# REGIONAL REPORTS
# =========================

@mcp.tool
def regional_report(business_date: str):

    print("Regional report called!")

    return get_database_regional_report(
        business_date
    )



@mcp.tool
def regional_dashboard(
    current_date: str,
    previous_date: str
):

    print("Regional dashboard called!")

    return get_regional_dashboard(
        current_date,
        previous_date
    )



@mcp.tool
def formatted_regional_dashboard(
    current_date: str,
    previous_date: str
):

    print("Formatted dashboard called!")

    dashboard = get_regional_dashboard(
        current_date,
        previous_date
    )

    return format_regional_dashboard(
        dashboard
    )



# =========================
# COMPLETE REPORT AUTOMATION
# =========================

@mcp.tool
def generate_regional_report(
    business_date: str,
    previous_date: str,
    recipient: str
):

    print("========== COMPLETE REGIONAL REPORT ==========")


    # Sync Toast Data

    print("Syncing regional data...")

    sync_result = sync_region(
        business_date
    )



    # Generate Dashboard

    print("Generating dashboard...")

    dashboard = get_regional_dashboard(
        business_date,
        previous_date
    )



    # Send PDF Email

    print("Sending report email...")

    email_result = send_regional_report(
        business_date,
        previous_date,
        recipient
    )


    return {

        "status": "success",

        "business_date": business_date,

        "sync": sync_result,

        "email": email_result,

        "executive_summary": dashboard["executive_summary"]

    }



# =========================
# PDF EMAIL DELIVERY
# =========================

@mcp.tool
def send_regional_report_email(
    current_date: str,
    previous_date: str,
    recipient: str
):

    print("Sending regional report email!")

    return send_regional_report(
        current_date,
        previous_date,
        recipient
    )



# =========================
# MANAGEMENT
# =========================

@mcp.tool
def manager_briefing(business_date: str):

    print("Manager briefing called!")

    return get_manager_briefing(
        business_date
    )



@mcp.tool
def regional_manager_briefing(business_date: str):

    print("Regional manager briefing called!")

    return get_regional_manager_briefing(
        business_date
    )



# =========================
# AI EXECUTIVE REPORTS
# =========================

@mcp.tool
def daily_briefing(business_date: str):

    print("Daily briefing called!")

    return get_daily_briefing(
        business_date
    )



@mcp.tool
def executive_briefing(business_date: str):

    print("Executive briefing called!")

    return get_executive_briefing(
        business_date
    )



@mcp.tool
def executive_summary(
    current_date: str,
    previous_date: str
):

    print("Executive summary called!")

    return get_executive_summary(
        current_date,
        previous_date
    )



# =========================
# ANALYTICS
# =========================

@mcp.tool
def trend_analysis(
    date1: str,
    date2: str
):

    print("Trend analysis called!")

    return get_trend_analysis(
        date1,
        date2
    )



@mcp.tool
def weekly_report(end_date: str):

    print("Weekly report called!")

    return get_weekly_report(
        end_date
    )



@mcp.tool
def sales_forecast(business_date: str):

    print("Forecast called!")

    return get_forecast(
        business_date
    )



@mcp.tool
def hourly_sales(business_date: str):

    print("Hourly sales called!")

    return get_hourly_sales(
        business_date
    )



@mcp.tool
def menu_analysis(business_date: str):

    print("Menu analysis called!")

    return get_menu_analysis(
        business_date
    )



@mcp.tool
def compare_dates(
    date1: str,
    date2: str
):

    print("Compare dates called!")

    return get_compare_report(
        date1,
        date2
    )



# =========================
# START SERVER
# =========================

if __name__ == "__main__":

    print("🚀 Toast AI MCP Server Running...")
    print("Database folder:")
    print(BASE_DIR)

    mcp.run()