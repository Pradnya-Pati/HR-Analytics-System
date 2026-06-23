import sqlite3

# Connect database
conn = sqlite3.connect(
    r'D:\DA,DS projects\HR-Analytics-System\database.db',
    check_same_thread=False
)

cursor = conn.cursor()

# =========================
# USERS TABLE
# =========================

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
''')

# =========================
# PREDICTIONS TABLE
# =========================

cursor.execute('''
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_number INTEGER,
    age INTEGER,
    department TEXT,
    monthly_income INTEGER,
    overtime TEXT,
    job_satisfaction INTEGER,
    prediction TEXT,
    risk_score REAL
)
''')

conn.commit()

# =========================
# DEFAULT LOGIN
# =========================

cursor.execute(
    "SELECT * FROM users WHERE username='admin'"
)

user = cursor.fetchone()

if not user:

    cursor.execute('''
    INSERT INTO users (
        username,
        password
    )
    VALUES (?, ?)
    ''', (
        'admin',
        'admin123'
    ))

    conn.commit()

# =========================
# SAVE PREDICTION
# =========================

def save_prediction(
    employee_number,
    age,
    department,
    monthly_income,
    overtime,
    job_satisfaction,
    prediction,
    risk_score
):

    cursor.execute('''
    INSERT INTO predictions (
        employee_number,
        age,
        department,
        monthly_income,
        overtime,
        job_satisfaction,
        prediction,
        risk_score
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        employee_number,
        age,
        department,
        monthly_income,
        overtime,
        job_satisfaction,
        prediction,
        risk_score
    ))

    conn.commit()

# =========================
# FETCH PREDICTIONS
# =========================

def fetch_predictions():

    cursor.execute('''
    SELECT * FROM predictions
    ORDER BY id DESC
    ''')

    return cursor.fetchall()

# =========================
# DELETE PREDICTION
# =========================

def delete_prediction(record_id):

    cursor.execute('''
    DELETE FROM predictions
    WHERE id=?
    ''', (record_id,))

    conn.commit()

# =========================
# UPDATE PREDICTION
# =========================

def update_prediction(
    record_id,
    employee_number,
    age,
    department,
    monthly_income,
    overtime,
    job_satisfaction
):

    cursor.execute('''
    UPDATE predictions
    SET
        employee_number=?,
        age=?,
        department=?,
        monthly_income=?,
        overtime=?,
        job_satisfaction=?
    WHERE id=?
    ''', (
        employee_number,
        age,
        department,
        monthly_income,
        overtime,
        job_satisfaction,
        record_id
    ))

    conn.commit()