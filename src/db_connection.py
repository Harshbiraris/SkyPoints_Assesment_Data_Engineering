import psycopg2

def get_connection():
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="skypoints_db",
            user="postgres",
            password="Harsh@123",
            port="5432"
        )

        print("PostgreSQL connected successfully!")
        return conn

    except Exception as e:
        print("Database connection failed:", e)
        return None