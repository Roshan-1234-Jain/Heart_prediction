import mysql.connector

def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="upgrad",
        database="heart_prediction"
    )

    return conn