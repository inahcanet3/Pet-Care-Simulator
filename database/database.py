import os
import sqlite3
import sys
from pathlib import Path


def get_database_path():
    """Return a writable database path for both source and packaged apps."""
    if getattr(sys, "frozen", False):
        # Keep user data outside the temporary PyInstaller extraction folder.
        data_dir = Path(os.environ.get("APPDATA", Path.home())) / "PetCareSimulator"
        data_dir.mkdir(parents=True, exist_ok=True)
        return data_dir / "pet_care.db"

    project_dir = Path(__file__).resolve().parents[1]
    database_dir = project_dir / "database"
    database_dir.mkdir(parents=True, exist_ok=True)
    return database_dir / "pet_care.db"


DATABASE_PATH = get_database_path()


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def create_database():
    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS pets (
                pet_id INTEGER PRIMARY KEY AUTOINCREMENT,
                pet_name TEXT NOT NULL,
                animal_type TEXT NOT NULL,
                adoption_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS pet_stats (
                pet_id INTEGER PRIMARY KEY,
                happiness INTEGER DEFAULT 100,
                wellness INTEGER DEFAULT 100,
                energy INTEGER DEFAULT 100,
                hunger INTEGER DEFAULT 0,
                FOREIGN KEY (pet_id) REFERENCES pets(pet_id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS action_types (
                action_id INTEGER PRIMARY KEY,
                action_name TEXT NOT NULL UNIQUE
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS action_history (
                action_log_id INTEGER PRIMARY KEY AUTOINCREMENT,
                pet_id INTEGER NOT NULL,
                action_id INTEGER NOT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                happiness_change INTEGER,
                wellness_change INTEGER,
                energy_change INTEGER,
                hunger_change INTEGER,
                FOREIGN KEY (pet_id) REFERENCES pets(pet_id),
                FOREIGN KEY (action_id) REFERENCES action_types(action_id)
            )
        """)
        actions = [(1, "Feed"), (2, "Play"), (3, "Clean"), (4, "Sleep"), (5, "Pet")]
        cursor.executemany(
            "INSERT OR IGNORE INTO action_types (action_id, action_name) VALUES (?, ?)",
            actions,
        )
    print(f"Pet Care Simulator database ready: {DATABASE_PATH}")


if __name__ == "__main__":
    create_database()
