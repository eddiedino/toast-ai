from toast_sync import sync_store_date


# =========================
# TOAST STORES
# =========================

STORES = [

    {
        "name": "Tacos La Villa - Visalia - 2545 S Mooney Blvd",
        "guid": "3d91683d-53f2-403d-b93f-e34bb8ca3749"
    },

    {
        "name": "Tacos La Villa - Porterville - 785 N Newcomb St",
        "guid": "725621d8-92a6-49b9-b148-6c9d7863bf59"
    },

    {
        "name": "Tacos La Villa - White Ln - 2518 White Ln",
        "guid": "cd8fb544-047b-47d7-9390-156c381a2e8f"
    },

    {
        "name": "Tacos La Villa - Shafter - 135 Central Valley Hwy",
        "guid": "946f88a8-2ff9-4d5c-b804-511a97aaec7f"
    },

    {
        "name": "Tacos La Villa - Visalia #2 - 2125 North Dinuba Boulevard",
        "guid": "2ed7203a-5feb-46b2-9bba-b74ace93acbc"
    },

    {
        "name": "Tacos La Villa - Fresno - 1904 W Olive Ave",
        "guid": "883ae598-f4db-40d2-b541-f8747bb5a032"
    },

    {
        "name": "Tacos La Villa - Rosedale - 7530 Rosedale Hwy",
        "guid": "0d6df514-0aac-462e-aab7-4f890f315caa"
    },

    {
        "name": "Tacos La Villa - State Rd - 5646 State Rd",
        "guid": "8d2875cd-8d84-4d93-9ca1-bfca31530537"
    },

    {
        "name": "Tacos La Villa - Ming - 4525 Ming Ave",
        "guid": "b5aeccf1-30ad-4a79-aba9-ca20144e4161"
    },

    {
        "name": "Tacos La Villa - Lamont - 7930 Panama Rd",
        "guid": "519d100c-b152-4eb1-b76f-b0cdf10111d8"
    },

    {
        "name": "Tacos La Villa - Wible Rd - 1400 Wible Rd",
        "guid": "f39ea056-b00a-4498-8885-de447af010ca"
    }

]


# =========================
# REGIONAL SYNC
# =========================

def sync_region(
    business_date
):

    print("========== REGIONAL SYNC ==========")
    print("DATE:", business_date)


    results = []


    for store in STORES:

        try:

            result = sync_store_date(
                business_date,
                store["guid"],
                store["name"]
            )

            results.append(result)


        except Exception as e:

            print(
                "FAILED:",
                store["name"],
                e
            )

            results.append(
                {
                    "status": "failed",
                    "store": store["name"],
                    "error": str(e)
                }
            )


    return results

if __name__ == "__main__":

    from datetime import date, timedelta

    yesterday = (
        date.today() - timedelta(days=1)
    ).isoformat()

    sync_region(yesterday)