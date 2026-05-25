class Car:
    def __init__(
        self,
        id,
        brand,
        model,
        year,
        price_per_day,
        available,
        color="Rojo Neon",
        body_type="Descapotable",
        season="Verano",
        rentals_count=0,
        popularity_score=0,
    ):
        self.id = id
        self.brand = brand
        self.model = model
        self.year = year
        self.price_per_day = price_per_day
        self.available = bool(available)
        self.color = color
        self.body_type = body_type
        self.season = season
        self.rentals_count = rentals_count
        self.popularity_score = popularity_score

    @property
    def simulated_income(self):
        return round(self.price_per_day * self.rentals_count, 2)
