from app.dao.car_dao import CarDao
from app.domain.car import Car


class CarService:
    def __init__(self):
        self.car_dao = CarDao()

    def get_all_cars(self):
        return self.car_dao.find_all()

    def get_available_cars(self):
        return self.car_dao.find_available()

    def get_car_by_id(self, car_id):
        return self.car_dao.find_by_id(car_id)

    def create_car(self, form_data):
        car = self._build_car_from_form(form_data)
        self.car_dao.create(car)

    def update_car(self, car_id, form_data):
        car = self._build_car_from_form(form_data, car_id)
        self.car_dao.update(car)

    def delete_car(self, car_id):
        self.car_dao.delete(car_id)

    def get_analytics(self):
        cars = self.get_all_cars()
        available_count = len([car for car in cars if car.available])
        unavailable_count = len(cars) - available_count
        total_income = sum(car.simulated_income for car in cars)
        average_price = sum(car.price_per_day for car in cars) / len(cars) if cars else 0

        return {
            "kpis": {
                "total_cars": len(cars),
                "available_count": available_count,
                "unavailable_count": unavailable_count,
                "total_income": round(total_income, 2),
                "average_price": round(average_price, 2),
            },
            "top_rented": self._top_cars(cars, "rentals_count"),
            "top_profitable": self._top_cars(cars, "simulated_income"),
            "popular": self._top_cars(cars, "popularity_score"),
            "rentals_by_brand": self._group_sum(cars, "brand", "rentals_count"),
            "rentals_by_color": self._group_sum(cars, "color", "rentals_count"),
            "rentals_by_season": self._group_sum(cars, "season", "rentals_count"),
            "availability": {
                "labels": ["Disponibles", "No disponibles"],
                "values": [available_count, unavailable_count],
            },
        }

    def _build_car_from_form(self, form_data, car_id=None):
        brand = form_data.get("brand", "").strip()
        model = form_data.get("model", "").strip()
        year = int(form_data.get("year", 0))
        price_per_day = float(form_data.get("price_per_day", 0))
        available = form_data.get("available") == "on"
        color = form_data.get("color", "Rojo Neon").strip()
        body_type = form_data.get("body_type", "Descapotable").strip()
        season = form_data.get("season", "Verano").strip()
        rentals_count = int(form_data.get("rentals_count", 0))
        popularity_score = int(form_data.get("popularity_score", 0))

        if not brand or not model:
            raise ValueError("La marca y el modelo son obligatorios.")

        if year < 2000:
            raise ValueError("El anio debe ser 2000 o mayor.")

        if price_per_day <= 0:
            raise ValueError("El precio por dia debe ser mayor a cero.")

        if rentals_count < 0:
            raise ValueError("Los alquileres simulados no pueden ser negativos.")

        if popularity_score < 0 or popularity_score > 100:
            raise ValueError("La popularidad debe estar entre 0 y 100.")

        return Car(
            id=car_id,
            brand=brand,
            model=model,
            year=year,
            price_per_day=price_per_day,
            available=available,
            color=color,
            body_type=body_type,
            season=season,
            rentals_count=rentals_count,
            popularity_score=popularity_score,
        )

    def _top_cars(self, cars, attribute):
        sorted_cars = sorted(cars, key=lambda car: getattr(car, attribute), reverse=True)
        return {
            "labels": [f"{car.brand} {car.model}" for car in sorted_cars[:6]],
            "values": [getattr(car, attribute) for car in sorted_cars[:6]],
        }

    def _group_sum(self, cars, group_attribute, sum_attribute):
        totals = {}
        for car in cars:
            key = getattr(car, group_attribute)
            totals[key] = totals.get(key, 0) + getattr(car, sum_attribute)

        ordered_totals = sorted(totals.items(), key=lambda item: item[1], reverse=True)
        return {
            "labels": [item[0] for item in ordered_totals],
            "values": [item[1] for item in ordered_totals],
        }
