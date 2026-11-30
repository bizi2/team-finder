# TeamFinder — итоговый проект (Вариант 2)

Платформа для поиска единомышленников по pet-проектам.
Реализован **Вариант 2**: «Навыки пользователей, фильтрация участников по навыкам».

## Запуск

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver