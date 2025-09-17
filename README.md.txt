# 🐍 Flask CRUD API (Intern Task)

This is a simple *Flask REST API* for managing users.  
It supports basic CRUD operations: *Create, Read, Update, Delete*.  
Data is stored *in-memory* (list), so it resets when you restart the server.

---

## 🚀 Features
- GET /users → Get all users
- POST /users → Add a new user
- PUT /users/<id> → Update an existing user
- DELETE /users/<id> → Delete a user

---

## ⚙ Installation

### 1. Clone this repo
```bash
git clone https://github.com/your-username/flask-crud-api.git
cd flask-crud-api

2. Create virtual environment (optional but recommended)

python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate  # On Linux/Mac

3. Install dependencies

pip install flask


---

▶ Run the Server

python app.py

Server will start at:
👉 http://127.0.0.1:5000/users


---

📌 API Usage (via curl)

1. Get all users

curl http://127.0.0.1:5000/users

2. Add new user

curl -X POST http://127.0.0.1:5000/users \
-H "Content-Type: application/json" \
-d '{"id":1,"name":"Manoj","email":"manoj@example.com"}'

3. Update user

curl -X PUT http://127.0.0.1:5000/users/1 \
-H "Content-Type: application/json" \
-d '{"name":"Manoj Kumar","email":"manojk@example.com"}'

4. Delete user

curl -X DELETE http://127.0.0.1:5000/users/1


---

📂 Project Structure

flask-crud-api/
│── app.py        # Main Flask app
│── README.md     # Documentation


---

📝 Notes

This project uses an in-memory list as a data store.

Data will be cleared every time you restart the server.

For real applications, connect it with a database (e.g., SQLite, MySQL, PostgreSQL).



---

👨‍💻 Author

Manoj Sundarrajan

BB College of Engineering, Thanjavur

Intern Task – Flask CRUD API