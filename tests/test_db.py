# tests/test_db.py

def test_example():
    assert 1 + 1 == 2


def test_database_connection():
    import pymysql
    from pymysql import OperationalError

    try:
        # Replace with your MySQL credentials
        connection = pymysql.connect(
            host="127.0.0.1",
            port=3306,
            user="root",
            password="Quartz@123",
            database="fall_prevention_db"
        )

        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                result = cursor.fetchone()
                assert result == (1,), "Database connection test failed"
        finally:
            connection.close()
    except OperationalError as e:
        assert False, f"Error connecting to MySQL: {e}"
