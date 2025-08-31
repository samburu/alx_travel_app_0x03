8. Update README.md
# alx_travel_app_0x03

## Background Task Management with Celery

This project configures **Celery with RabbitMQ** to handle background tasks for booking confirmation emails.

## Setup
Install dependencies:
```bash
pip install -r requirements.txt
```

## Start RabbitMQ:
```bash
sudo service rabbitmq-server start
```

## Run Celery worker:

```bash
celery -A alx_travel_app worker -l info
```

## Run Django server:
```bash
python manage.py runserver
```