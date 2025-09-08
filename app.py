from flask import Flask, request, render_template
import mysql.connector  #before you import kinldy install the connector(python -m pip install mysql.connector)
app = Flask(__name__)


def db_connection():
    return mysql.connector.connect(
        host = "localhost",
        database = "testdb",
        user = "root",
        password = ''
    )

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods = ["POST"])
def submit():
    uname = request.form["username"]
    email = request.form["email"]
    conn = db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, email) VALUES (%s, %s)", (uname, email))
    conn.commit()
    cursor.close()
    return  "Data Saved Successfully"
if __name__ == "__main__":
    app.run(debug=True)