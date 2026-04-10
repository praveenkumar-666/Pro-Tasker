# db_operations.py
import mysql.connector
from config import DB_SETTINGS

def get_db_connection():
    return mysql.connector.connect(**DB_SETTINGS)

def add_task(description, deadline):
    if not description:
        return "Task description cannot be empty."
    
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        query = "INSERT INTO TASKS (description, deadline, status) VALUES (%s, %s, %s)"
        cursor.execute(query, (description, deadline, 'pending'))
        conn.commit()
        return "Task added successfully!"
    except Exception as e:
        return f"Error: {e}"
    finally:
        conn.close()

def view_tasks():
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks")
        return cursor.fetchall()
    except Exception as e:
        print(f"Error fetching tasks: {e}")
        return []
    finally:
        conn.close()

def delete_task(task_id):
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE ID = %s", (task_id,))
        conn.commit()
        return "Task deleted successfully"
    except Exception as e:
        return f"Error: {e}"
    finally:
        conn.close()

def update_task_status(task_id, status):
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE tasks SET status = %s WHERE ID = %s", (status, task_id))
        conn.commit()
        return "Task status updated successfully"
    except Exception as e:
        return f"Error: {e}"
    finally:
        conn.close()