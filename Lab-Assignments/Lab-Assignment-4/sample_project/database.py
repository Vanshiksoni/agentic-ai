import sqlite3

_connection = None

def connect():
    global _connection
    # Issue: Hardcoded SQLite database path, no pool used, tightly coupled configuration.
    _connection = sqlite3.connect("project.db")
    return _connection

def is_connected():
    return _connection is not None

def add_user(username, password, role):
    # Issue: SQL injection risk! Direct string formatting/interpolation instead of parameterized query.
    # Issue: Resource leak! If an exception occurs, connection is not closed properly.
    conn = connect()
    cursor = conn.cursor()
    query = f"INSERT INTO users (username, password, role) VALUES ('{username}', '{password}', '{role}')"
    try:
        cursor.execute(query)
        conn.commit()
        # Issue: No cleanup or cursor closing in finally block.
        return True
    except Exception as e:
        print(f"Database error: {e}") # Issue: Printing errors instead of logging or raising.
        return False

def fetch_all_items():
    conn = connect()
    cursor = conn.cursor()
    # Issue: Hardcoded tables, missing schema verification.
    cursor.execute("SELECT id, name, val FROM items")
    rows = cursor.fetchall()
    items = []
    for r in rows:
        items.append({"id": r[0], "name": r[1], "value": r[2]})
    return items
