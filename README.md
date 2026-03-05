# 🎓 UNI-BAQ — Explorador de Oferta Académica de Barranquilla

Proyecto de práctica backend con Python usando Pandas, Matplotlib y Flask.

## Estructura del proyecto

```
UNI-BAQ/
│
├── api/
│   ├── http/
│   │   ├── dto/res/
│   │   │   └── paginated_dto.py       ← Estructura de respuesta paginada
│   │   └── query_controller.py        ← Controlador HTTP: define las rutas Flask
│   │
│   └── services/
│       ├── generate_plots_service.py       ← Genera y guarda gráficas con Matplotlib
│       ├── load_dataset_service.py         ← Carga y limpia el CSV con Pandas
│       ├── retrieve_universities_service.py     ← Lógica para listar universidades
│       └── retrieve_university_details_service.py  ← Lógica para detalle de una universidad
│
├── data/
│   └── data.csv                       ← Dataset original de universidades
│
├── public/                            ← Archivos estáticos (gráficas generadas)
│
├── view/                              ← Templates HTML para Flask (Jinja2)
│
├── venv/                              ← Entorno virtual de Python
├── README.md
└── requirements.txt
```

## Orden de desarrollo

1. **`load_dataset_service.py`** → Carga y limpia los datos con Pandas
2. **`generate_plots_service.py`** → Genera gráficas y las guarda en `/public`
3. **`retrieve_universities_service.py`** → Consultas y filtros sobre el dataset
4. **`retrieve_university_details_service.py`** → Detalle de programas por universidad
5. **`paginated_dto.py`** → Define la estructura JSON de respuestas paginadas
6. **`query_controller.py`** → Expone todo como rutas Flask

## Instalación

```bash
# Crear y activar entorno virtual
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# Instalar dependencias
pip install -r requirements.txt
```

## Ejecutar el servidor

### Con Python (local)

```bash
python api/app.py # Punto de arranque de la aplicación
```

### Con Docker

```bash
# Construir y ejecutar con Docker Compose
docker compose up --build

# O con Docker directamente
docker build -t uni-baq .
docker run -p 5000:5000 -v $(pwd)/data:/app/data uni-baq
```

La aplicación estará disponible en `http://localhost:5000`

## Dependencias principales

```
flask
pandas
matplotlib
```