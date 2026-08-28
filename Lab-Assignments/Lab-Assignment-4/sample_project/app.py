from flask import Flask, request, jsonify
import database
import auth
import utils

app = Flask(__name__)

# Issue: Tightly coupled, directly calling database methods without a service layer.
# Issue: Duplicated routing patterns and lack of validation.

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Missing payload"}), 400
    
    username = data.get('username')
    password = data.get('password')
    
    # Issue: Weak authentication flow, vulnerable to injection if auth module is not secure.
    user = auth.authenticate_user(username, password)
    if user:
        token = auth.generate_token(username)
        return jsonify({"status": "success", "token": token}), 200
    return jsonify({"status": "failed", "message": "Invalid credentials"}), 401

@app.route('/users/create', methods=['POST'])
def create_user():
    data = request.get_json()
    # Issue: Poor input validation, username and password can be empty.
    username = data.get('username')
    password = data.get('password')
    role = data.get('role', 'user')
    
    # Issue: Duplicated logic for checking database connection.
    if not database.is_connected():
        database.connect()
        
    # Issue: Tight coupling and SQL injection vulnerability in database layer (handled in database.py).
    success = database.add_user(username, password, role)
    if success:
        return jsonify({"status": "success", "message": f"User {username} created"}), 201
    return jsonify({"status": "failed", "message": "Could not create user"}), 500

@app.route('/items', methods=['GET'])
def get_items():
    # Issue: Duplicate logic for checking database connection.
    if not database.is_connected():
        database.connect()
    
    # Issue: Inefficient sorting and data handling done at application level rather than database.
    items = database.fetch_all_items()
    sorted_items = utils.inefficient_sort(items)
    return jsonify(sorted_items), 200

if __name__ == '__main__':
    app.run(port=5000)
