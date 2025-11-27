import pyodbc
def get_connection():
    return pyodbc.connect(
        'DRIVER={SQL Server};'
        'SERVER=9790db559c4d551;'
        'DATABASE=TaskManager;'
        'Trusted_Connection=yes;'
    )
def test_connection():
    try:
        conn = get_connection()
        print("Connected!")
        conn.close()
    except Exception as e:
        print("failed", e)
test_connection()