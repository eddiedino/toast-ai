from executive_briefing import get_executive_briefing


def get_daily_briefing(business_date):

    briefing = get_executive_briefing(
        business_date
    )


    message = f"""
GOOD MORNING REGIONAL UPDATE
Date: {business_date}


{briefing}


TODAY'S FOCUS:

1. Review stores with labor concerns.
2. Coach low average ticket locations on add-ons.
3. Share best practices from top efficiency stores.
"""


    return message
