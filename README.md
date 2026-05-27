# MediControl - Sistema de Gestión Médica

Sistema monolítico modular desarrollado con Flask, SQLAlchemy y Bootstrap.

## Requisitos previos

- Python 3.10 o superior
- pip (viene instalado con Python)

## Instalación paso a paso

### 1. Clonar o descomprimir el proyecto
```
cd MediControl
```

### 2. Crear entorno virtual
```
python -m venv venv
```

### 3. Activar el entorno virtual

**Windows:**
```
venv\Scripts\activate
```

**Linux / Mac:**
```
source venv/bin/activate
```

### 4. Instalar dependencias
```
pip install -r requirements.txt
```

### 5. Inicializar migraciones
```
flask db init
flask db migrate -m "Migración inicial"
flask db upgrade
```

### 6. Ejecutar la aplicación
```
python run.py
```

Abrir en el navegador: http://127.0.0.1:5000

## Estructura del proyecto

```
MediControl/
├── app/
│   ├── __init__.py          # Application Factory (create_app)
│   ├── config.py            # Configuración (SQLite, Secret Key)
│   ├── models.py            # Modelos: Medico, Paciente, Cita
│   ├── blueprints/
│   │   ├── medicos/         # Blueprint /medicos
│   │   ├── pacientes/       # Blueprint /pacientes
│   │   └── citas/           # Blueprint /citas
│   └── templates/
│       ├── base.html        # Plantilla base (Navbar + Sidebar)
│       ├── medicos/
│       ├── pacientes/
│       └── citas/
├── run.py                   # Punto de entrada
├── requirements.txt
└── .env
```

## Funcionalidades

- CRUD completo de Médicos (nombre, especialidad)
- CRUD completo de Pacientes (nombre, teléfono)
- CRUD completo de Citas (fecha, hora, médico, paciente)
- Relaciones: Un médico → muchas citas, Un paciente → muchas citas
- Interfaz Bootstrap 5 responsive con sidebar de navegación
