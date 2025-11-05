import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="appuser",
    password="app_password123",   # same password you set earlier
    database="course_db_new"
)

cursor = db.cursor()

cursor.execute("SHOW TABLES;")
print("✅ Connected successfully! Tables found:")
for table in cursor:
    print(table)