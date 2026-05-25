# NEON RENTAL CARS

Aplicacion web en Python Flask con arquitectura MVC, CRUD de autos y dashboard de analiticas simuladas para una flota premium de renta de autos estilo Miami retro futurista.

## Estructura

```text
renta-autos-harness/
├── run.py
├── requirements.txt
└── app/
    ├── __init__.py
    ├── controllers/
    │   └── car_controller.py
    ├── dao/
    │   └── car_dao.py
    ├── database/
    │   └── db.py
    ├── domain/
    │   └── car.py
    ├── services/
    │   └── car_service.py
    ├── static/
    │   ├── css/
    │   │   └── style.css
    │   └── img/
    │       └── miami-night-drive.png
    └── views/
        ├── analytics.html
        ├── base.html
        ├── car_form.html
        ├── index.html
        └── cars.html
```

## Que hace cada parte

- `run.py`: punto de entrada para iniciar Flask.
- `app/__init__.py`: crea la aplicacion, inicializa SQLite y registra las rutas.
- `app/domain/car.py`: define la entidad `Car`.
- `app/dao/car_dao.py`: contiene las consultas SQL para crear, leer, actualizar y eliminar autos.
- `app/services/car_service.py`: contiene la logica de negocio y validacion de autos.
- `app/database/db.py`: maneja la conexion a SQLite, crea la tabla `cars` y carga datos iniciales.
- `app/controllers/car_controller.py`: define las rutas del CRUD y decide que vista mostrar.
- `app/views/`: contiene las vistas HTML.
- `app/static/css/style.css`: contiene el diseno Miami night, neon, glassmorphism y responsive.
- `app/static/img/miami-night-drive.png`: imagen hero generada para la identidad visual.

## Rutas principales

- `/`: pagina de inicio.
- `/cars`: listado completo de autos.
- `/cars/available`: listado de autos disponibles.
- `/cars/new`: formulario para crear un auto.
- `/cars/<id>/edit`: formulario para editar un auto.
- `/cars/<id>/delete`: elimina un auto por POST.
- `/analytics`: dashboard con graficos de alquileres, rentabilidad, popularidad, disponibilidad e ingresos simulados.

## Funcionalidades

- CRUD completo de autos.
- Separacion MVC con `domain`, `dao` y `service`.
- SQLite con datos iniciales de flota Miami premium.
- Vista responsive para mobile y desktop.
- Dashboard visual con Chart.js.
- Metricas simuladas:
  - autos mas alquilados
  - autos mas rentables
  - alquileres por marca
  - alquileres por color
  - alquileres por temporada
  - autos mas populares
  - disponibilidad actual
  - ingresos simulados

## Instalacion

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecucion

```bash
python run.py
```

Luego abrir:

```text
http://127.0.0.1:5000
```

## Prueba rapida

```bash
python -m compileall app run.py
```
