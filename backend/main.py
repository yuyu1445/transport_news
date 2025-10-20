from flask import Flask, render_template, jsonify, request
import psycopg2

app = Flask(__name__)

# 🔗 Connessione al DB Docker
def get_connection():
    return psycopg2.connect(
        host="localhost",      # o il nome del container se usi docker-compose
        port="3306",
        database="TRANSPORT_NEWS_DB",
        user="TRANSPORT_NEWS_USER",
        password="DPALSEMSND2019@"
    )

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/items', methods=['GET'])
def get_items():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT nome FROM db;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    items = [r[0] for r in rows]
    return jsonify(items)

@app.route('/api/items', methods=['POST'])
def add_item():
    data = request.get_json()
    nome = data['item']

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO db (nome) VALUES (%s);", (nome,))
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"message": "Elemento aggiunto"}), 201

if __name__ == '__main__':
    app.run(debug=True)
