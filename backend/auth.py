import sqlite3
import os
import hashlib
import requests
from dotenv import load_dotenv


load_dotenv()



# =========================
# DATABASE LOCATION
# =========================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


DATABASE = os.path.join(
    BASE_DIR,
    "users.db"
)



# =========================
# TOAST TOKEN
# =========================

_access_token = None



def get_access_token():

    global _access_token


    if _access_token:
        return _access_token



    client_id = os.getenv("TOAST_CLIENT_ID")

    client_secret = os.getenv("TOAST_CLIENT_SECRET")

    api_url = os.getenv("TOAST_API_URL")



    if not api_url:

        raise Exception(
            "TOAST_API_URL missing"
        )



    response = requests.post(

        f"{api_url.rstrip('/')}/authentication/v1/authentication/login",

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


    return _access_token





# =========================
# PASSWORD HASH
# =========================

def hash_password(password):

    return hashlib.sha256(
        password.encode()
    ).hexdigest()





# =========================
# CONNECTION
# =========================

def get_connection():

    return sqlite3.connect(
        DATABASE
    )





# =========================
# CREATE TABLE
# =========================

def create_users_table():

    conn = get_connection()

    cursor = conn.cursor()



    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT UNIQUE,

        password TEXT,

        role TEXT,

        email TEXT,

        region TEXT,

        store TEXT

    )
    """)



    conn.commit()

    conn.close()



    create_default_admin()





# =========================
# DEFAULT USERS
# =========================

def create_default_admin():

    conn = get_connection()

    cursor = conn.cursor()



    users = [

        (
            "admin",
            "admin123",
            "admin",
            "all"
        ),

        (
            "fresno",
            "fresno123",
            "manager",
            "Tacos La Villa - Fresno - 1904 W Olive Ave"
        )

    ]



    for username,password,role,store in users:


        cursor.execute(

            """
            SELECT username
            FROM users
            WHERE username = ?

            """,

            (username,)

        )


        exists = cursor.fetchone()



        if not exists:


            cursor.execute(

                """
                INSERT INTO users
                (
                    username,
                    password,
                    role,
                    email,
                    region,
                    store
                )

                VALUES ("admin",
hash_password("admin123"),
"admin",
"admin@toastai.com",
"all",
"all")

                """,

                (

                    username,

                    hash_password(password),

                    role,

                    store

                )

            )


            print(
                "Created user:",
                username
            )



    conn.commit()

    conn.close()





# =========================
# CREATE USER
# =========================

def create_user(

    username,

    password,

    role="manager",

    email="",

    region="",

    store="all"

):

    conn = get_connection()

    cursor = conn.cursor()



    cursor.execute(

        """
        INSERT OR REPLACE INTO users
        (
            username,
            password,
            role,
            email,
            region,
            store
        )

        VALUES (username,
hash_password(password),
role,
email,
region,
store)

        """,

        (

            username,

            hash_password(password),

            role,

            store

        )

    )



    conn.commit()

    conn.close()





# =========================
# LOGIN
# =========================

def authenticate_user(

    username,

    password

):

    conn = get_connection()

    cursor = conn.cursor()



    cursor.execute(

        """
        SELECT username,password,role,store
        FROM users
        WHERE username = ?

        """,

        (username,)

    )



    user = cursor.fetchone()


    conn.close()



    print("===================")
    print("AUTH USER:")
    print(user)
    print("===================")



    if not user:

        return None



    if user[1] != hash_password(password):

        return None



    return {

        "username": user[0],

        "role": user[2],

        "store": user[3]

    }