def generate_manager_coaching(priority_actions):

    coaching = []


    for store in priority_actions:

        name = store["store"]

        issues = store["issues"]


        if "High overtime" in str(issues):

            coaching.append({

                "store": name,

                "conversation": 
                "Review schedule accuracy, staffing overlap, and productivity by daypart.",

                "goal":
                "Reduce overtime without impacting service."

            })


        elif "Low average ticket" in str(issues):

            coaching.append({

                "store": name,

                "conversation":
                "Coach team on suggestive selling, drinks, and combo opportunities.",

                "goal":
                "Increase average ticket."

            })


        elif "Low labor efficiency" in str(issues):

            coaching.append({

                "store": name,

                "conversation":
                "Review deployment and ensure labor matches sales volume.",

                "goal":
                "Improve revenue per labor hour."

            })


    return coaching