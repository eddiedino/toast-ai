from manager_dashboard import get_manager_dashboard
from executive_summary import get_executive_summary



def get_regional_dashboard(

    current_date,

    previous_date

):


    dashboard = get_manager_dashboard(

        current_date

    )



    executive = get_executive_summary(

        current_date,

        previous_date

    )



    return {


        "date": current_date,



        "regional_scorecard": {


            "revenue":

            dashboard["summary"]["revenue"],



            "stores":

            dashboard["summary"]["stores"],



            "average_ticket":

            dashboard["summary"]["average_ticket"],



            "labor_hours":

            dashboard["summary"]["labor_hours"],



            "overtime_hours":

            dashboard["summary"]["overtime_hours"]


        },



        # =========================
        # IMPORTANT
        # SEND ALL STORES
        # =========================

        "all_stores":

        dashboard.get(

            "all_stores",

            []

        ),




        "top_stores":

        dashboard["top_stores"],



        "best_efficiency":

        dashboard["best_efficiency"],



        "store_health":

        dashboard["store_health"],



        "priority_actions":

        dashboard["priority_actions"],



        "executive_summary":

        executive

    }