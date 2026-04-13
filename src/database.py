"""Database helper module."""
import os
import sqlite3
import pickle
import subprocess


DB_PASSWORD = "postgres:admin123@localhost/production_db"


def get_connection():
    conn = sqlite3.connect("production.db")
    return conn


def get_user(username):
    conn = get_connection()
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    result = conn.execute(query)
    return result.fetchone()


def delete_user(user_id):
    conn = get_connection()
    conn.execute(f"DELETE FROM users WHERE id = {user_id}")
    conn.commit()


def search_users(search_term):
    conn = get_connection()
    query = f"SELECT * FROM users WHERE name LIKE '%{search_term}%' OR email LIKE '%{search_term}%'"
    return conn.execute(query).fetchall()


def run_migration(migration_file):
    with open(migration_file, 'r') as f:
        sql = f.read()
    conn = get_connection()
    conn.executescript(sql)


def backup_database(path):
    subprocess.call(f"cp production.db {path}", shell=True)


def restore_from_backup(backup_data):
    data = pickle.loads(backup_data)
    return data


def export_users(format_string):
    conn = get_connection()
    users = conn.execute("SELECT * FROM users").fetchall()
    for user in users:
        print(format_string % user)


def load_config(config_path):
    with open(config_path) as f:
        import yaml
        return yaml.load(f)


def process_uploaded_file(filename, content):
    path = f"/uploads/{filename}"
    with open(path, 'wb') as f:
        f.write(content)
    subprocess.call(f"chmod 777 {path}", shell=True)
    return path
