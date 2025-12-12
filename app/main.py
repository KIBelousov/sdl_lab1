import json
import psycopg
from getpass import getpass

with open("config.json") as f:
    cfg = json.load(f)

user = input("user: ")
pwd = getpass("password: ")

params = {
    "host": cfg["host"],
    "port": cfg["port"],
    "dbname": cfg["dbname"],
    "user": user,
    "password": pwd
}

with psycopg.connect(**params) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT version()")
        print(cur.fetchone()[0])

        cur.execute("""
            SELECT datcollate, datctype
            FROM pg_database
            WHERE datname = current_database()
        """)
        c = cur.fetchone()
        print("lc_collate:", c[0])
        print("lc_ctype:", c[1])

        for p in ["lc_messages", "lc_numeric", "lc_time"]:
            cur.execute("SELECT current_setting(%s, true)", (p,))
            print(p + ":", cur.fetchone()[0])

