
import sqlite3
from config import Config


def create_database():
    """Create the student database and table if they do not exist."""

    connection = sqlite3.connect(Config.DATABASE)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                marks REAL NOT NULL
            )
        """)

        connection.commit()
        print("Student database initialized successfully!")

    finally:
        connection.close()


if __name__ == "__main__":
    create_database()
