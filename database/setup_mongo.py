from pymongo import MongoClient
from datetime import datetime

client = MongoClient("mongodb://localhost:27017/")
db = client["ai_hr_db"]

employees = db["employees"]
leaves = db["leaves"]

employees.delete_many({})
leaves.delete_many({})

employees.insert_many([
    {"employee_id": "E101", "name": "Amit", "role": "Employee"},
    {"employee_id": "E102", "name": "Neha", "role": "Employee"},
    {"employee_id": "HR01", "name": "Rohit", "role": "HR"}
])

leaves.insert_many([
    {"employee_id": "E101", "type": "Sick", "date": datetime(2024, 5, 10)},
    {"employee_id": "E101", "type": "Casual", "date": datetime(2024, 6, 2)},
    {"employee_id": "E101", "type": "Casual", "date": datetime(2024, 9, 12)},
    {"employee_id": "E102", "type": "Sick", "date": datetime(2024, 7, 5)},
    {"employee_id": "E102", "type": "Casual", "date": datetime(2024, 7, 6)},
    {"employee_id": "E102", "type": "Sick", "date": datetime(2024, 7, 9)},
    {"employee_id": "E102", "type": "Casual", "date": datetime(2024, 7, 5)},
     {"employee_id": "E105", "type": "Sick", "date": datetime(2024, 8, 5)},
    {"employee_id": "E105", "type": "Casual", "date": datetime(2024, 8, 6)},
    {"employee_id": "E105", "type": "Sick", "date": datetime(2024, 8, 9)},
    {"employee_id": "E105", "type": "Casual", "date": datetime(2024, 8, 5)},
    {"employee_id": "E105", "type": "Earned", "date": datetime(2024, 8, 10)},

])

attendance = db["attendance"]
attendance.delete_many({})

attendance.insert_many([
    {"employee_id": "E101", "date": datetime(2024, 9, 10), "status": "Present"},
    {"employee_id": "E101", "date": datetime(2024, 9, 11), "status": "Present"},
    {"employee_id": "E101", "date": datetime(2024, 9, 12), "status": "Absent"},
    {"employee_id": "E101", "date": datetime(2024, 9, 13), "status": "WFH"},
    {"employee_id": "E102", "date": datetime(2024, 9, 10), "status": "Present"},
])

print("✅ MongoDB initialized successfully")
