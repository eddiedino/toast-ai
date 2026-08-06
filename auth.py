import os
import requests
from dotenv import load_dotenv

load_dotenv()


_access_token = None



# =========================
# TOAST TOKEN
# =========================

def get_access_token():

    global _access_token


    if _access_token:

        return _access_token



    client_id = os.getenv(
        "TOAST_CLIENT_ID"
    )

    client_secret = os.getenv(
        "TOAST_CLIENT_SECRET"
    )

    api_url = os.getenv(
        "TOAST_API_URL"
    )


    if not api_url:

        raise Exception(
            "TOAST_API_URL missing"
        )



    if not client_id or not client_secret:

        raise Exception(
            "Toast credentials missing"
        )



    api_url = api_url.rstrip("/")



    response = requests.post(

        f"{api_url}/authentication/v1/authentication/login",

        json={

            "clientId": client_id,

            "clientSecret": client_secret,

            "userAccessType":
            "TOAST_MACHINE_CLIENT"

        },

        headers={

            "Content-Type":
            "application/json",

            "Accept":
            "application/json"

        },

        timeout=15

    )



    response.raise_for_status()



    _access_token = (
        response
        .json()
        ["token"]
        ["accessToken"]
    )



    print(
        "✅ Toast token cached"
    )


    return _access_token





# =========================
# USER TABLE FUNCTIONS
# =========================

def create_users_table():

    import sqlite3


    conn = sqlite3.connect(
        "users.db"
    )

    cursor = conn.cursor()


    cursor.execute("""

    CREATE TABLE IF NOT EXISTS users (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT UNIQUE,

        password TEXT,

        role TEXT

    )

    """)


    conn.commit()

    conn.close()




def authenticate_user(
    username,
    password
):

    import sqlite3


    conn = sqlite3.connect(
        "users.db"
    )

    cursor = conn.cursor()


    cursor.execute(

        """

        SELECT username, role

        FROM users

        WHERE username=?

        AND password=?

        """,

        (
            username,
            password
        )

    )


    user = cursor.fetchone()


    conn.close()



    if not user:

        return None



    return {

        "username":
        user[0],

        "role":
        user[1]

    }