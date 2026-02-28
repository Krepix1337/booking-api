# 🏨 Hotel Booking API

Бэкенд для бронирования отелей с поддержкой Redis, Celery, FastAPI, PostgreSQL, Docker и красивого фронтенда.

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

---

## 🚀 Функции

✅ Бронирование номеров  
✅ Поиск отелей по локации и датам  
✅ Простой фронтенд через Jinja2  
✅ Аутентификация через JWT  
✅ Отправка email (через Yandex)  
✅ Асинхронные задачи (Celery + Redis)  
✅ Кэширование (Redis)  
✅ Мониторинг: Prometheus + Grafana + Flower  
✅ Админка (SQLAdmin)  
✅ Документация: Swagger + Redoc  
✅ Версионирование API  
✅ Деплой через Docker

---

## 🖼️ Скриншоты

### 📄 Главная страница
![Hotels Page](screenshots/hotels.png)
![Hotels Page](screenshots/hotels_1.png)
![Hotels Page](screenshots/hotels_2.png)

### 📘 Swagger — бэкенд
![Swagger](screenshots/swagger_1.png)
![Swagger](screenshots/swagger_2.png)

### 📊 Админка
![Admin Panel](screenshots/admin.png)

### 📈 Grafana — мониторинг Prometheus
![Grafana](screenshots/grafana.png)

---

## 🛠️ Запуск проекта

- 🔗 API: [http://localhost:8000/docs](http://localhost:8000/docs)
- 🔗 Фронтенд: [http://localhost:8000/pages/hotels](http://localhost:8000/pages/hotels)
- 🔗 Admin: [http://localhost:8000/admin](http://localhost:8000/admin)
- 🔗 Flower: [http://localhost:5555](http://localhost:5555)

---

## 🧰 Стек

| Технология | Назначение         |
|------------|--------------------|
| FastAPI    | Бэкенд             |
| PostgreSQL | Хранение данных    |
| Redis      | Кэш, Celery брокер |
| Celery     | Асинхронные задачи |
| Docker     | Контейнеризация    |
| Grafana    | Визуализация       |
| Prometheus | Мониторинг         |
| SQLAdmin   | Админка            |

---

## 🙋 Автор

👤 **Krepix**  
📧 buchin00@yandex.ru  
📍 Россия

---

## ⭐ Если понравилось — поставь звезду!