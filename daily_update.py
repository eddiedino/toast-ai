from regional_sync import sync_region
from datetime import date, timedelta


def run():

    yesterday = (
        date.today() - timedelta(days=1)
    ).isoformat()

    print("==========================")
    print("AUTO DAILY SYNC")
    print("DATE:", yesterday)
    print("==========================")


    sync_region(yesterday)


    print("SYNC COMPLETE")


if __name__ == "__main__":
    run()