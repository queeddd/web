Создание виртуального окружения:\
python -m venv .venv

Активация (Windows):\
.venv\Scripts\activate

Установка зависимостей:\
pip install -r requirements.txt

Запуск сервера:\
uvicorn main:app --reload

Swagger UI:\
http://127.0.0.1:8000/docs

Выключить окружение:\
deactivate


Проверка запросов:\

POST /api/users/ — создать пользователя → запомнить id
POST /api/users/login — проверить авторизацию

POST /api/courses/ — создать курс (можно указать author_id)
PUT /api/courses/{id}, 
DELETE /api/courses/{id} — редактирование/удаление

POST /api/tasks/ — создать задание с course_id
PUT /api/tasks/{id}
DELETE /api/tasks/{id} — редактирование/удаление

POST /api/attempts/ — отправить решение (task_id, user_id, answer)
GET /api/attempts/{id} — получить результат и рекомендацию
