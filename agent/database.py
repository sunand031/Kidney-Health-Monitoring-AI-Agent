import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "kidney.db")


def create_database():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            patient_name TEXT,

            age INTEGER,

            prediction TEXT,

            confidence REAL,

            recommendation TEXT
        )
    """)

    conn.commit()

    conn.close()


def save_patient(name, age, prediction, confidence, recommendation):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO patients
        (patient_name,age,prediction,confidence,recommendation)

        VALUES(?,?,?,?,?)
    """,

    (name, age, prediction, confidence, recommendation))

    conn.commit()

    conn.close()


def view_records():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients")

    rows = cursor.fetchall()

    conn.close()

    return rows