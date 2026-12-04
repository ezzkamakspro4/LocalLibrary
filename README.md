# LocalLibrary — УП.05
Учебный каталог на основе проекта MDN (https://github.com/mdn/django-locallibrary-tutorial, исходная ревизия 3120b43). Добавлены поиск по фрагменту названия, два теста поиска, русская главная страница, навигация и демонстрационный фонд. Лицензия исходного примера включена в LICENSE.

## Запуск в Windows PowerShell
Из каталога с manage.py, в новой среде Python 3.14:
```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py loaddata demo
.\.venv\Scripts\python manage.py collectstatic --noinput
.\.venv\Scripts\python manage.py test
.\.venv\Scripts\python manage.py runserver
```
Открыть http://127.0.0.1:8000/catalog/. Демоданные загружаются в новую базу. Номера ISBN учебные.

## Показ выдачи
В отдельном терминале создайте администратора командой .\.venv\Scripts\python manage.py createsuperuser. Войдите в /admin/, создайте обычного пользователя и откройте один из экземпляров. Установите статус On loan, укажите читателя в Borrower и дату возврата в Due back. Сохраните. В другом профиле браузера войдите как читатель и откройте «Мои выдачи». Под администратором откройте «Все выдачи», перейдите к продлению и выберите дату в пределах четырёх недель. Для возврата в панели администратора смените статус на Available и очистите поля читателя и даты.

## Структура и развёртывание
Код приложения расположен в catalog/, настройки проекта — в locallibrary/, шаблоны входа — в templates/registration/. Стили включены в проект. Для загрузки с GitHub выберите Code → Download ZIP или клонируйте репозиторий. Перед запуском перейдите в каталог с manage.py.

Для Linux-сервера предусмотрен Procfile с миграциями, сборкой статики и запуском Gunicorn. Задайте DJANGO_DEBUG=False, отдельный DJANGO_SECRET_KEY, DJANGO_ALLOWED_HOSTS и DJANGO_CSRF_TRUSTED_ORIGINS. Для PostgreSQL укажите DATABASE_URL. Локальная демонстрация использует SQLite.
