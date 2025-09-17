from flask import Flask, request, jsonify

# Flask app create
app = Flask(__name__)

# In-memory data store (list of users)
users = []

# GET all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)

# POST - add new user
@app.route('/users', methods=['POST'])
def add_user():
    data = request.get_json()
    users.append(data)
    return jsonify({"message": "User added!", "user": data}), 201

# PUT - update user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    for user in users:
        if user.get("id") == user_id:
            user.update(data)
            return jsonify({"message": "User updated!", "user": user})
    return jsonify({"error": "User not found"}), 404

# DELETE - remove user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    for user in users:
        if user.get("id") == user_id:
            users.remove(user)
            return jsonify({"message": "User deleted!"})
    return jsonify({"error": "User not found"}), 404

# Run Flask app
if __name__ == "__main__":
    print("🔥 Flask server running... Open http://127.0.0.1:5000/users")
    app.run(debug=True, port=5000)
