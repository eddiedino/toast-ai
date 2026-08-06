from database_regional_report import get_database_regional_report



def get_compare_report(
    date1,
    date2
):


    current = get_database_regional_report(
        date2
    )


    previous = get_database_regional_report(
        date1
    )



    current_revenue = current.get(
        "total_revenue",
        0
    )


    previous_revenue = previous.get(
        "total_revenue",
        0
    )



    current_ticket = current.get(
        "regional_average_ticket",
        0
    )


    previous_ticket = previous.get(
        "regional_average_ticket",
        0
    )



    current_labor = current.get(
        "total_labor_hours",
        0
    )


    previous_labor = previous.get(
        "total_labor_hours",
        0
    )



    current_overtime = current.get(
        "total_overtime_hours",
        0
    )


    previous_overtime = previous.get(
        "total_overtime_hours",
        0
    )



    return {


        "current_date": date2,

        "previous_date": date1,



        "revenue": {

            "current":
            current_revenue,

            "previous":
            previous_revenue,

            "change":
            round(
                current_revenue - previous_revenue,
                2
            )

        },



        "average_ticket": {

            "current":
            current_ticket,

            "previous":
            previous_ticket,

            "change":
            round(
                current_ticket - previous_ticket,
                2
            )

        },



        "labor_hours": {

            "current":
            current_labor,

            "previous":
            previous_labor,

            "change":
            round(
                current_labor - previous_labor,
                2
            )

        },



        "overtime_hours": {

            "current":
            current_overtime,

            "previous":
            previous_overtime,

            "change":
            round(
                current_overtime - previous_overtime,
                2
            )

        }

    }