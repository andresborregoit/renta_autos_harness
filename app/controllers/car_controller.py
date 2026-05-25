from flask import Blueprint, redirect, render_template, request, url_for

from app.services.car_service import CarService


car_bp = Blueprint("cars", __name__)
car_service = CarService()


@car_bp.route("/")
def home():
    return render_template("index.html")


@car_bp.route("/cars")
def list_cars():
    cars = car_service.get_all_cars()
    return render_template("cars.html", cars=cars)


@car_bp.route("/cars/available")
def list_available_cars():
    cars = car_service.get_available_cars()
    return render_template("cars.html", cars=cars, only_available=True)


@car_bp.route("/cars/new")
def new_car():
    return render_template("car_form.html", car=None, error=None)


@car_bp.route("/cars", methods=["POST"])
def create_car():
    try:
        car_service.create_car(request.form)
        return redirect(url_for("cars.list_cars"))
    except ValueError as error:
        return render_template("car_form.html", car=None, error=error)


@car_bp.route("/cars/<int:car_id>/edit")
def edit_car(car_id):
    car = car_service.get_car_by_id(car_id)

    if car is None:
        return redirect(url_for("cars.list_cars"))

    return render_template("car_form.html", car=car, error=None)


@car_bp.route("/cars/<int:car_id>/update", methods=["POST"])
def update_car(car_id):
    car = car_service.get_car_by_id(car_id)

    if car is None:
        return redirect(url_for("cars.list_cars"))

    try:
        car_service.update_car(car_id, request.form)
        return redirect(url_for("cars.list_cars"))
    except ValueError as error:
        return render_template("car_form.html", car=car, error=error)


@car_bp.route("/cars/<int:car_id>/delete", methods=["POST"])
def delete_car(car_id):
    car_service.delete_car(car_id)
    return redirect(url_for("cars.list_cars"))


@car_bp.route("/analytics")
def analytics():
    dashboard = car_service.get_analytics()
    return render_template("analytics.html", dashboard=dashboard)
