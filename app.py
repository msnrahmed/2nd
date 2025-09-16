# app.py
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to My Simple Flask Site!</h1>"

if __name__ == "__main__":
    # host=0.0.0.0 makes it accessible externally
    # port=5000 is default, can be changed
    app.run(host="0.0.0.0", port=5000, debug=True)
