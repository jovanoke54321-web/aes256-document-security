import mysql.connector
import streamlit as st


def query(sql, params=(), fetch=False):
    conn = mysql.connector.connect(**st.secrets["mysql"])
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(sql, params)
        if fetch:
            return cur.fetchall()
        conn.commit()
    finally:
        conn.close()


def log(user_id, action, result, file_id=None):
    query("INSERT INTO activity_logs (user_id, file_id, action, result) "
          "VALUES (%s, %s, %s, %s)", (user_id, file_id, action, result))