from flask import Flask, request, jsonify
import mysql.connector
import os

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

@app.route('/health')
def health():
    return {"status": "ok"}

@app.route('/api/posts', methods=['GET'])
def get_posts():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM posts")
    return jsonify(cursor.fetchall())

@app.route('/api/posts/<int:id>', methods=['GET'])
def get_post(id):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM posts WHERE id=%s", (id,))
    return jsonify(cursor.fetchone())

@app.route('/api/posts', methods=['POST'])
def create_post():
    data = request.json
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO posts (title, content) VALUES (%s, %s)",
        (data['title'], data['content'])
    )
    db.commit()
    return {"message": "created"}

@app.route('/api/posts/<int:id>', methods=['PUT'])
def update_post(id):
    data = request.json
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE posts SET title=%s, content=%s WHERE id=%s",
        (data['title'], data['content'], id)
    )
    db.commit()
    return {"message": "updated"}

@app.route('/api/posts/<int:id>', methods=['DELETE'])
def delete_post(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM posts WHERE id=%s", (id,))
    db.commit()
    return {"message": "deleted"}

app.run(host='0.0.0.0', port=5000)