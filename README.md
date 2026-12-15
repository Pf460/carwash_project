# carwash_project

---

Учебный проект по МДК РКИС

Инструкция по запуску

1. Склонировать репозиторий
````bash
git clone https://github.com/Pf460/carwash_project.git
````

2. Создать и активировать виртуальное окружение
````bash
python -m venv .venv
.venv\Scripts\Activate

или

source .venv/bin/activate
````

3. Установка зависимостей
````bash
pip install -r requirements.txt
````

4. Миграции
````bash
python manage.py migrate
````

Сервер разработчика доступен по адресу: http://127.0.0.1:8000/

Тестовое приложение: http://127.0.0.1:8000/test/

Админ-панель: http://127.0.0.1:8000/admin/
