from db_util import get_connection

class TaskDAO:
    @staticmethod
    def add_task(title, description, due_date, priority, status):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Tasks (title, description, due_date, priority, status)
            VALUES (?, ?, ?, ?, ?)
        """, (title, description, due_date, priority, status))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def get_task(task_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Tasks WHERE task_id = ?", (task_id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_alltasks():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Tasks")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def delete_task(task_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Tasks WHERE task_id = ?", (task_id,))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def update_description(task_id, new_description):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE Tasks SET description = ? WHERE task_id = ?", (new_description, task_id))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def update_date(task_id, new_date):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE Tasks SET due_date = ? WHERE task_id = ?", (new_date, task_id))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def update_priority(task_id, new_priority):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE Tasks SET priority = ? WHERE task_id = ?", (new_priority, task_id))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def update_status(task_id, new_status):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE Tasks SET status = ? WHERE task_id = ?", (new_status, task_id))
        conn.commit()
        cursor.close()
        conn.close()
