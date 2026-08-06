from collections import defaultdict

from orders import get_orders
from employees import get_employees


def get_employee_performance(business_date):
    orders = get_orders(business_date)
    employees = get_employees()

    performance = defaultdict(lambda: {
        "employee": "Unknown",
        "sales": 0.0,
        "orders": 0,
        "average_ticket": 0.0
    })

    for order in orders:

        if order.get("voided"):
            continue

        server = order.get("server")

        if not server:
            continue

        employee_guid = server.get("guid")

        if not employee_guid:
            continue

        employee_name = employees.get(employee_guid, "Unknown")

        for check in order.get("checks", []):

            if check.get("voided"):
                continue

            amount = check.get("totalAmount", 0)

            performance[employee_guid]["employee"] = employee_name
            performance[employee_guid]["sales"] += amount
            performance[employee_guid]["orders"] += 1

    leaderboard = []

    for employee in performance.values():

        if employee["orders"] > 0:
            employee["average_ticket"] = round(
                employee["sales"] / employee["orders"],
                2
            )

        employee["sales"] = round(employee["sales"], 2)

        leaderboard.append(employee)

    leaderboard.sort(
        key=lambda x: x["sales"],
        reverse=True
    )

    return leaderboard