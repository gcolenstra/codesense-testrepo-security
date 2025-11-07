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
    try:
        data = request.get_json()
        if not data or 'username' not in data or 'password' not in data:
            return jsonify({"error": "Missing username or password"}), 400
        username = data['username']
        password = data['password']
        if database.authenticate_user(username, password):
            return jsonify({"success": True, "token": "hardcoded-token-123"})
        return jsonify({"success": False}), 401
    except Exception as e:
        return jsonify({"error": "Invalid request"}), 400

@app.route('/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        if not data or 'username' not in data or 'email' not in data or 'password' not in data:
            return jsonify({"error": "Missing required fields"}), 400
        database.create_user(data['username'], data['email'], data['password'])
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"error": "Registration failed"}), 500

if __name__ == '__main__':
    database.init_db()
    app.run(debug=True)