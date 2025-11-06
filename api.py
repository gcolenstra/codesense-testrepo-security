"""
REST API endpoints
"""
from flask import Flask, request, jsonify
import database

app = Flask(__name__)

@app.route('/users', methods=['GET'])
def get_users():
    users = database.get_all_users()
    return jsonify(users)

@app.route('/user/<username>', methods=['GET'])
def get_user(username):
    user = database.get_user_by_username(username)
    if user:
        return jsonify({"username": user[1], "email": user[2]})
    return jsonify({"error": "Not found"}), 404

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data['username']
    password = data['password']
    if database.authenticate_user(username, password):
        return jsonify({"success": True, "token": "hardcoded-token-123"})
    return jsonify({"success": False}), 401

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    database.create_user(data['username'], data['email'], data['password'])
    return jsonify({"success": True})

if __name__ == '__main__':
    database.init_db()
    app.run(debug=True)
