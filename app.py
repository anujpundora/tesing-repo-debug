from flask import Flask
from auth import login

app = Flask(__name__)

@app.route("/login", methods=["POST"])
def login_route():
    return login()

# ❌ syntax error below
def broken_function()
    print("This will crash")