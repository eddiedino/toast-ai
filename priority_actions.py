def generate_priority_actions(
    store_health,
    alerts,
    recommendations
):

    priority_map = {}


    # -------------------------
    # STORE HEALTH ANALYSIS
    # -------------------------

    for store in store_health:

        name = store["store"]

        score = store["health_score"]


        if name not in priority_map:

            priority_map[name] = {

                "store": name,

                "priority": "MEDIUM",

                "issues": [],

                "actions": []

            }


        if score < 75:

            priority_map[name]["priority"] = "HIGH"

            priority_map[name]["issues"].append(
                f"Health score {score}/100"
            )



    # -------------------------
    # ALERT ANALYSIS
    # -------------------------

    for alert in alerts:

        name = alert["store"]


        if name not in priority_map:

            priority_map[name] = {

                "store": name,

                "priority": "MEDIUM",

                "issues": [],

                "actions": []

            }


        issue = alert["issue"]


        if issue in [
            "High overtime",
            "Low labor efficiency"
        ]:

            priority_map[name]["priority"] = "HIGH"


        priority_map[name]["issues"].append(
            f"{issue}: {alert['details']}"
        )



    # -------------------------
    # RECOMMENDATION ANALYSIS
    # -------------------------

    for rec in recommendations:

        name = rec["store"]


        if name not in priority_map:

            priority_map[name] = {

                "store": name,

                "priority": rec["priority"],

                "issues": [],

                "actions": []

            }


        priority_map[name]["actions"].append(
            rec["recommendation"]
        )


        if rec["priority"] == "HIGH":

            priority_map[name]["priority"] = "HIGH"



    # -------------------------
    # BUILD FINAL OUTPUT
    # -------------------------

    priorities = []


    for store, data in priority_map.items():

        priorities.append({

            "priority": data["priority"],

            "store": store,

            "issues": list(
                set(data["issues"])
            ),

            "recommended_action": (
                data["actions"][0]
                if data["actions"]
                else "Review store execution."
            )

        })



    # HIGH FIRST

    priorities.sort(
        key=lambda x:
        0 if x["priority"] == "HIGH"
        else 1
    )



    # ONLY RETURN STORES WITH ISSUES

    return [
        x for x in priorities
        if x["issues"]
    ][:5]