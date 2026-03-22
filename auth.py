from flask import request
import sqlite3

def login():
    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # ❌ SQL Injection vulnerability
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    user = cursor.execute(query).fetchone()

    # ❌ logic bug
    if user:
        return "Login Failed"  # wrong logic
    else:
        return "Login Success"