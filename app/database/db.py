import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATABASE_PATH = BASE_DIR / "neon_rental_cars.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS cars (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            brand TEXT NOT NULL,
            model TEXT NOT NULL,
            year INTEGER NOT NULL,
            price_per_day REAL NOT NULL,
            available INTEGER NOT NULL,
            color TEXT NOT NULL DEFAULT 'Rojo Neon',
            body_type TEXT NOT NULL DEFAULT 'Descapotable',
            season TEXT NOT NULL DEFAULT 'Verano',
            rentals_count INTEGER NOT NULL DEFAULT 0,
            popularity_score INTEGER NOT NULL DEFAULT 0
        )
        """
    )

    _ensure_column(cursor, "color", "TEXT NOT NULL DEFAULT 'Rojo Neon'")
    _ensure_column(cursor, "body_type", "TEXT NOT NULL DEFAULT 'Descapotable'")
    _ensure_column(cursor, "season", "TEXT NOT NULL DEFAULT 'Verano'")
    _ensure_column(cursor, "rentals_count", "INTEGER NOT NULL DEFAULT 0")
    _ensure_column(cursor, "popularity_score", "INTEGER NOT NULL DEFAULT 0")
    _update_existing_cars(cursor)
    _seed_miami_fleet(cursor)

    connection.commit()
    connection.close()


def _ensure_column(cursor, column_name, column_definition):
    cursor.execute("PRAGMA table_info(cars)")
    existing_columns = [column["name"] for column in cursor.fetchall()]

    if column_name not in existing_columns:
        cursor.execute(f"ALTER TABLE cars ADD COLUMN {column_name} {column_definition}")


def _update_existing_cars(cursor):
    cursor.execute(
        """
        UPDATE cars
        SET
            color = CASE
                WHEN color IS NULL OR color = '' THEN 'Rojo Neon'
                ELSE color
            END,
            body_type = CASE
                WHEN body_type IS NULL OR body_type = '' THEN 'Descapotable'
                ELSE body_type
            END,
            season = CASE
                WHEN season IS NULL OR season = '' THEN 'Verano'
                ELSE season
            END,
            rentals_count = CASE
                WHEN rentals_count = 0 THEN id * 9 + 12
                ELSE rentals_count
            END,
            popularity_score = CASE
                WHEN popularity_score = 0 THEN 70 + (id * 3)
                ELSE popularity_score
            END
        """
    )


def _seed_miami_fleet(cursor):
    cursor.execute("SELECT COUNT(*) FROM cars")
    total_cars = cursor.fetchone()[0]

    if total_cars == 0:
        fleet = [
            ("Ferrari", "Portofino Miami", 2025, 420.00, 1, "Rojo Sunset", "Descapotable", "Verano", 96, 98),
            ("Porsche", "911 Cabriolet Vice", 2025, 360.00, 1, "Rosa Neon", "Descapotable", "Verano", 88, 96),
            ("Mercedes", "SL Roadster Night", 2024, 310.00, 1, "Negro Gloss", "Roadster", "Primavera", 72, 91),
            ("BMW", "Z4 Palm Edition", 2024, 220.00, 1, "Azul Electrico", "Descapotable", "Verano", 64, 86),
            ("Audi", "R8 Spyder Sunset", 2025, 390.00, 0, "Naranja Sunset", "Spyder", "Otono", 79, 94),
            ("Tesla", "Roadster Neon", 2026, 450.00, 1, "Rojo Neon", "Electrico", "Verano", 110, 99),
            ("Lexus", "LC Convertible Luxe", 2024, 260.00, 1, "Blanco Perla", "Descapotable", "Invierno", 48, 80),
            ("Maserati", "MC20 Cielo Drive", 2025, 520.00, 0, "Violeta Night", "Spyder", "Verano", 67, 93),
        ]
    else:
        fleet = [
            ("Ferrari", "Portofino Miami", 2025, 420.00, 1, "Rojo Sunset", "Descapotable", "Verano", 96, 98),
            ("Porsche", "911 Cabriolet Vice", 2025, 360.00, 1, "Rosa Neon", "Descapotable", "Verano", 88, 96),
            ("Mercedes", "SL Roadster Night", 2024, 310.00, 1, "Negro Gloss", "Roadster", "Primavera", 72, 91),
            ("Tesla", "Roadster Neon", 2026, 450.00, 1, "Rojo Neon", "Electrico", "Verano", 110, 99),
        ]

    for car in fleet:
        cursor.execute(
            "SELECT id FROM cars WHERE brand = ? AND model = ?",
            (car[0], car[1]),
        )
        if cursor.fetchone() is None:
            cursor.execute(
                """
                INSERT INTO cars (
                    brand, model, year, price_per_day, available,
                    color, body_type, season, rentals_count, popularity_score
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                car,
            )
