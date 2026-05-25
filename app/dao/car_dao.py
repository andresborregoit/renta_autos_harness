from app.database.db import get_connection
from app.domain.car import Car


class CarDao:
    @staticmethod
    def _row_to_car(row):
        return Car(
            id=row["id"],
            brand=row["brand"],
            model=row["model"],
            year=row["year"],
            price_per_day=row["price_per_day"],
            available=row["available"],
            color=row["color"],
            body_type=row["body_type"],
            season=row["season"],
            rentals_count=row["rentals_count"],
            popularity_score=row["popularity_score"],
        )

    def find_all(self):
        connection = get_connection()
        rows = connection.execute(
            """
            SELECT
                id, brand, model, year, price_per_day, available,
                color, body_type, season, rentals_count, popularity_score
            FROM cars
            ORDER BY id DESC
            """
        ).fetchall()
        connection.close()

        return [self._row_to_car(row) for row in rows]

    def find_available(self):
        connection = get_connection()
        rows = connection.execute(
            """
            SELECT
                id, brand, model, year, price_per_day, available,
                color, body_type, season, rentals_count, popularity_score
            FROM cars
            WHERE available = 1
            ORDER BY price_per_day ASC
            """
        ).fetchall()
        connection.close()

        return [self._row_to_car(row) for row in rows]

    def find_by_id(self, car_id):
        connection = get_connection()
        row = connection.execute(
            """
            SELECT
                id, brand, model, year, price_per_day, available,
                color, body_type, season, rentals_count, popularity_score
            FROM cars
            WHERE id = ?
            """,
            (car_id,),
        ).fetchone()
        connection.close()

        if row is None:
            return None

        return self._row_to_car(row)

    def create(self, car):
        connection = get_connection()
        connection.execute(
            """
            INSERT INTO cars (
                brand, model, year, price_per_day, available,
                color, body_type, season, rentals_count, popularity_score
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                car.brand,
                car.model,
                car.year,
                car.price_per_day,
                int(car.available),
                car.color,
                car.body_type,
                car.season,
                car.rentals_count,
                car.popularity_score,
            ),
        )
        connection.commit()
        connection.close()

    def update(self, car):
        connection = get_connection()
        connection.execute(
            """
            UPDATE cars
            SET
                brand = ?,
                model = ?,
                year = ?,
                price_per_day = ?,
                available = ?,
                color = ?,
                body_type = ?,
                season = ?,
                rentals_count = ?,
                popularity_score = ?
            WHERE id = ?
            """,
            (
                car.brand,
                car.model,
                car.year,
                car.price_per_day,
                int(car.available),
                car.color,
                car.body_type,
                car.season,
                car.rentals_count,
                car.popularity_score,
                car.id,
            ),
        )
        connection.commit()
        connection.close()

    def delete(self, car_id):
        connection = get_connection()
        connection.execute("DELETE FROM cars WHERE id = ?", (car_id,))
        connection.commit()
        connection.close()
