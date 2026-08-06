from anthropic import Anthropic
from dotenv import load_dotenv
import os



# =========================
# LOAD ENVIRONMENT
# =========================

ENV_PATH = os.path.join(
    os.path.dirname(__file__),
    "../.env"
)


load_dotenv(
    ENV_PATH
)


API_KEY = os.getenv(
    "CLAUDE_API_KEY"
)


print("======================")
print("CLAUDE KEY CHECK:")
print(API_KEY is not None)
print("======================")



# =========================
# CLAUDE CLIENT
# =========================

client = Anthropic(
    api_key=API_KEY
)




# =========================
# STORE AI
# =========================

def ask_claude(question, data):


    print("==============================")
    print("AI RECEIVED DATA:")
    print(data)
    print("==============================")


    if "toast_data" in data:

        data = data["toast_data"]



    sales = data.get(
        "sales",
        {}
    )


    labor = data.get(
        "labor",
        {}
    )



    revenue = sales.get(
        "total_revenue",
        0
    )


    orders = sales.get(
        "orders",
        0
    )


    ticket = sales.get(
        "average_ticket",
        0
    )


    overtime = labor.get(
        "overtime_hours",
        0
    )


    labor_hours = labor.get(
        "labor_hours",
        0
    )


    labor_cost = labor.get(
        "labor_cost",
        0
    )



    response = f"""
🤖 Toast AI Executive Briefing


Question:

{question}



📊 PERFORMANCE SUMMARY


Revenue:

${revenue:,.2f}


Orders:

{orders}


Average Ticket:

${ticket:.2f}



👥 LABOR PERFORMANCE


Labor Hours:

{labor_hours}


Overtime Hours:

{overtime}


Labor Cost:

${labor_cost:,.2f}



⚠ PRIORITY ACTIONS

"""



    if overtime >= 8:

        response += f"""

1. High overtime detected.

Current overtime:
{overtime} hours.

Action:
Review scheduling, shift overlap,
and peak-hour staffing.

"""



    if ticket < 25:

        response += f"""

2. Average ticket opportunity.

Current average ticket:
${ticket:.2f}

Action:
Coach upselling, drinks,
combos, and add-ons.

"""



    if revenue >= 5000:

        response += """

3. Revenue strength.

Store is producing strong daily sales.
Maintain current operating rhythm.

"""



    return response





# =========================
# REGIONAL CLAUDE AI
# =========================

def ask_regional_claude(question, data):


    stores = data.get(
        "stores",
        []
    )


    prompt = f"""

You are Toast AI, a restaurant regional operations analyst.

You analyze multiple restaurant locations for regional managers.


Restaurant Data:

{stores}



User Question:

{question}



Create an executive regional briefing.


Include:


🚨 PRIORITY STORE

Identify which store needs the most attention.

Explain using actual numbers.


📊 REGIONAL PERFORMANCE

Summarize overall performance.


⚠ OPERATIONAL RISKS

Analyze:

- Overtime
- Labor cost
- Labor efficiency
- Average ticket
- Revenue


🎯 RECOMMENDED ACTIONS

Give specific actions a regional manager should take.


Use actual store names and metrics.
Do not give generic advice.

"""

    try:

        response = client.messages.create(

        model="claude-3-5-sonnet-20241022",

        max_tokens=2500,

        temperature=0.3,

        messages=[

            {
                "role": "user",
                "content": prompt
            }

        ]

        )

        return response.content[0].text


    except Exception as e:

        print("Claude unavailable:", e)


        stores = data.get(
            "stores",
            []
        )


        if not stores:

            return """
🤖 Toast AI Executive Briefing

No store data available.
"""


        priority = sorted(
            stores,
            key=lambda x: x.get(
                "overtime_hours",
                0
            ),
            reverse=True
        )[0]


        revenue_total = sum(
            s.get("revenue",0)
            for s in stores
        )


        labor_total = sum(
            s.get("labor_cost",0)
            for s in stores
        )


        return f"""
🤖 Toast AI Executive Briefing


🚨 PRIORITY STORE

{priority['store']}


Reason:

Overtime:
{priority['overtime_hours']} hours

Labor Cost:
${priority['labor_cost']:,.2f}

Revenue:
${priority['revenue']:,.2f}



📊 REGIONAL PERFORMANCE

Total Stores:
{len(stores)}

Regional Revenue:
${revenue_total:,.2f}

Labor Cost:
${labor_total:,.2f}



🎯 RECOMMENDED ACTIONS

1. Review staffing schedules at the priority location.

2. Reduce unnecessary overtime during slower periods.

3. Focus on improving average ticket through upselling.

"""