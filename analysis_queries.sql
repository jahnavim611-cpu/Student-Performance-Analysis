-- Student Performance Analysis
-- Run these queries in SQLite after creating the table/importing student_scores.csv.

CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY,
    student_name TEXT NOT NULL,
    python_score INTEGER NOT NULL,
    sql_score INTEGER NOT NULL,
    dbms_score INTEGER NOT NULL,
    attendance_percent INTEGER NOT NULL
);

-- 1. View all records
SELECT * FROM students;

-- 2. Average score by subject
SELECT
    ROUND(AVG(python_score), 2) AS avg_python,
    ROUND(AVG(sql_score), 2) AS avg_sql,
    ROUND(AVG(dbms_score), 2) AS avg_dbms
FROM students;

-- 3. Calculate each student's average score
SELECT
    student_name,
    ROUND((python_score + sql_score + dbms_score) / 3.0, 2) AS average_score
FROM students
ORDER BY average_score DESC;

-- 4. Identify students who may need additional support (average below 60)
SELECT student_name
FROM students
WHERE (python_score + sql_score + dbms_score) / 3.0 < 60;

-- 5. Compare attendance and average score
SELECT
    CASE
        WHEN attendance_percent >= 90 THEN '90% and above'
        WHEN attendance_percent >= 80 THEN '80% to 89%'
        ELSE 'Below 80%'
    END AS attendance_group,
    COUNT(*) AS student_count,
    ROUND(AVG((python_score + sql_score + dbms_score) / 3.0), 2) AS average_score
FROM students
GROUP BY attendance_group
ORDER BY attendance_group;
