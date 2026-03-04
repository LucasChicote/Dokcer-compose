import os
from flask import Flask, jsonify, request
import mysql.connector

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host="db",
        user="apiuser",
        password="apipass",
        database="battlerank"
    )

@app.route("/")
def home():
    return "🎮 BattleRank API funcionando!"

@app.route("/leaderboard")
def leaderboard():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM players ORDER BY pontuacao DESC")
    dados = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(dados)

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)