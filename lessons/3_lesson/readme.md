Создание виртуального окружения:\
python -m venv .venv

Активация виртуального окружения (Windows):\
.venv\Scripts\activate

Должно появиться (.venv)

Установка зависимостей:\
pip install -r requirements.txt

Запуск сервера и проверка:\
uvicorn main:app --reload

Адрес в браузере:\
http://127.0.0.1:8000/api/

Выключить виртуальное окружение:\
deactivate