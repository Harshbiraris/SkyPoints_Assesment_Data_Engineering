
from src.db_connection import get_connection


def test_database_connection():
    conn = get_connection()

    assert conn is not None, "Database connection failed"

    cursor = conn.cursor()
    cursor.execute("SELECT version();")

    result = cursor.fetchone()

    assert result is not None

    cursor.close()
    conn.close()
