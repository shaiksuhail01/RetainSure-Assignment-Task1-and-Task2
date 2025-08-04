from flask import Blueprint, request, jsonify
from app.db import get_db_connection
from app.utils import hash_password, check_password

user_routes = Blueprint('user_routes', __name__)
conn = get_db_connection()
cursor = conn.cursor()

@user_routes.route('/', methods=['GET'])
def home():
    return jsonify({"message": "User Management System"}), 200

@user_routes.route('/users', methods=['GET'])
def get_all_users():
    try:
        cursor.execute("SELECT id, name, email FROM users")
        users = [dict(row) for row in cursor.fetchall()]
        return jsonify(users), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@user_routes.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    cursor.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    if user:
        return jsonify(dict(user)), 200
    return jsonify({"error": "User not found"}), 404

@user_routes.route('/users', methods=['POST'])
def create_user():
    try:
        data = request.get_json()
        name = data['name']
        email = data['email']
        password = data['password']
        hashed_pw = hash_password(password)
        cursor.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)", (name, email, hashed_pw))
        conn.commit()
        return jsonify({"message": "User created"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@user_routes.route('/user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    if not name or not email:
        return jsonify({"error": "Invalid input"}), 400
    cursor.execute("UPDATE users SET name = ?, email = ? WHERE id = ?", (name, email, user_id))
    conn.commit()
    return jsonify({"message": "User updated"}), 200

@user_routes.route('/user/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    return jsonify({"message": f"User {user_id} deleted"}), 200

@user_routes.route('/search', methods=['GET'])
def search_users():
    name = request.args.get('name')
    if not name:
        return jsonify({"error": "Please provide a name to search"}), 400
    cursor.execute("SELECT id, name, email FROM users WHERE name LIKE ?", ('%' + name + '%',))
    users = [dict(row) for row in cursor.fetchall()]
    return jsonify(users), 200

@user_routes.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    user = cursor.fetchone()
    if user and check_password(user['password'], password):
        return jsonify({"status": "success", "user_id": user['id']}), 200
    return jsonify({"status": "failed"}), 401
