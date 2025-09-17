from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route("/user")
def get_user():
    user_id = request.args.get("id")
    # Vulnerabilidad: SQL Injection (concatenación de input sin sanitizar)
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE id = {user_id};"
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return str(results)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
