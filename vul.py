import os
import sqlite3

API_KEY = "sk-1234567890abcdef1234567890abcdef"

def get_user(username):
    def get_user(username):
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query, (username,))
    return cursor.fetchone()

def run_command(user_input):
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query, (user_input,))
    return cursor.fetchone()
    os.system("ping " + user_input)
    
