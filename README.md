# Foundly API

A RESTful API for a Lost and Found Management System built with **Django** and **Django REST Framework**. Foundly helps users manage lost and found item reports by organizing item categories, locations, and report information.

## Tech Stack

- **Python 3.14**
- **Django 6.1**
- **Django REST Framework**
- **PostgreSQL**
- **Docker & Docker Compose**
- **drf-yasg** — API documentation (Swagger & ReDoc)

## Features

- **Category Management** — Create, retrieve, update, and delete item categories.
- **Location Management** — Manage locations where items are lost or found.
- **Item Report Management** — Manage lost and found item reports.
- **Report Status** — Track reports using `ACTIVE`, `RESOLVED`, and `CANCELLED` statuses.
- **API Documentation** — Explore and test endpoints through Swagger UI and ReDoc.

## Project Structure

```text
foundly/
├── categories/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── locations/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── reports/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── config/
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── manage.py
└── .env.example
```

## Getting Started

### Prerequisites

Make sure you have installed:

- Git
- Docker Engine
- Docker Compose

### 1. Clone the Repository

```bash
git clone https://github.com/Encrypsy/foundly-api.git
cd foundly-api
```

### 2. Configure Environment Variables

Create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

Adjust the database configuration in `.env`:

```env
DB_NAME=foundly_db
DB_USER=foundly_user
DB_PASSWORD=your_password
DB_HOST=db
DB_PORT=5432
```

### 3. Build and Run Containers

```bash
sudo docker compose up --build -d
```

### 4. Apply Database Migrations

```bash
sudo docker compose exec web python manage.py migrate
```

### 5. Access the API

Once the containers are running, access the API through:

| Service | URL |
|---|---|
| API Root | http://localhost:8000/api/ |
| Categories | http://localhost:8000/api/categories/ |
| Locations | http://localhost:8000/api/locations/ |
| Reports | http://localhost:8000/api/reports/ |
| Swagger UI | http://localhost:8000/swagger/ |
| ReDoc | http://localhost:8000/redoc/ |

## API Endpoints

### Categories

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/categories/` | Retrieve all categories |
| POST | `/api/categories/` | Create a category |
| GET | `/api/categories/{id}/` | Retrieve a category |
| PUT | `/api/categories/{id}/` | Update a category |
| PATCH | `/api/categories/{id}/` | Partially update a category |
| DELETE | `/api/categories/{id}/` | Delete a category |

### Locations

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/locations/` | Retrieve all locations |
| POST | `/api/locations/` | Create a location |
| GET | `/api/locations/{id}/` | Retrieve a location |
| PUT | `/api/locations/{id}/` | Update a location |
| PATCH | `/api/locations/{id}/` | Partially update a location |
| DELETE | `/api/locations/{id}/` | Delete a location |

### Item Reports

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/reports/` | Retrieve all item reports |
| POST | `/api/reports/` | Create an item report |
| GET | `/api/reports/{id}/` | Retrieve an item report |
| PUT | `/api/reports/{id}/` | Update an item report |
| PATCH | `/api/reports/{id}/` | Partially update an item report |
| DELETE | `/api/reports/{id}/` | Delete an item report |

## Report Types & Statuses

**Report Types**

- `LOST` — An item has been lost.
- `FOUND` — An item has been found.

**Report Statuses**

- `ACTIVE` — The report is currently active.
- `RESOLVED` — The report has been resolved.
- `CANCELLED` — The report has been cancelled.

## API Documentation

Foundly provides interactive API documentation through:

- **Swagger UI:** `/swagger/`
- **ReDoc:** `/redoc/`

These interfaces allow developers to explore available endpoints and test API requests.

## Development

To stop the containers:

```bash
sudo docker compose stop
```

To start them again:

```bash
sudo docker compose start
```

To view container logs:

```bash
sudo docker compose logs -f
```

## License

This project is currently developed for learning and development purposes.

---

**Foundly API** — A Lost and Found Management System API.