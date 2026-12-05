
import sqlite3
import matplotlib.pyplot as plt

# Connect to student database
connection = sqlite3.connect("student_analysis.db")
cursor = connection.cursor()

# Get average marks using SQL
query = """
SELECT
    AVG(python_score),
    AVG(sql_score),
    AVG(dbms_score)
FROM students;
"""

cursor.execute(query)
result = cursor.fetchone()

connection.close()

# Prepare chart data
subjects = ["Python", "SQL", "DBMS"]
averages = list(result)

# Create bar chart
plt.bar(subjects, averages)

plt.title("Average Student Performance")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.ylim(0, 100)
plt.show()
