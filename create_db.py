import sqlite3
import os

def add():
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pharmacydatabasemanagement.db')
    database = sqlite3.connect(database=db_path)
    cur = database.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS Information(
        REFERENCE_NO text PRIMARY KEY,
        PATIENT_NAME text,
        TYPE_OF_MED text,
        MED_NAME text,
        LOT_NO text,
        ISSUE_DT text,
        EXP_DT text,
        USES text,
        SIDE_EFFECT text,
        PRECAUTION text,
        DOSAGE text,
        PRICE text,
        QUANTITY text
    )""")
    database.commit()
    database.close()
    print("Database created successfully!")

if __name__ == "__main__":
    add()
