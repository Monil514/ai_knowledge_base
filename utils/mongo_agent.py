from pymongo import MongoClient
from datetime import datetime

class MongoAgent:
    def __init__(self, uri="mongodb://localhost:27017/", db_name="ai_hr_db"):
        self.client = MongoClient(uri)
        self.db = self.client[db_name]

    def get_attendance_summary(self, employee_id, month=9, year=2024):
        """Used for the detailed September 2024 breakdown."""
        attendance_col = self.db.attendance
        start_date = datetime(year, month, 1)
        end_date = datetime(year, month + 1, 1) if month < 12 else datetime(year + 1, 1, 1)

        records = attendance_col.find({
            "employee_id": employee_id,
            "date": {"$gte": start_date, "$lt": end_date}
        })

        summary = {"Present": 0, "Absent": 0, "WFH": 0}
        for r in records:
            status = r.get("status")
            if status in summary:
                summary[status] += 1
        return summary

    def get_detailed_leave_count(self, employee_id):
        """Counts documents in the actual 'leaves' collection."""
        leaves_col = self.db.leaves
        # This will return 3 for E101 based on your setup script
        return leaves_col.count_documents({"employee_id": employee_id})