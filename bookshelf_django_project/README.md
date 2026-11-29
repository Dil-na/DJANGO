# Bookshelf Django Project

A small Django website matching the supplied Bookshelf screenshots.

## 1. Install Python and create a virtual environment

```bash
python -m venv venv
```

Windows:
```bash
venv\Scripts\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

## 2. Install Django

```bash
pip install -r requirements.txt
```

## 3. Run the development server

Run these commands from the folder containing `manage.py`:

```bash
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Pages

- `/` — Home
- `/books/` — All books
- `/books/2/` — Book details
- `/about/` — About

The example book data is stored in `library/views.py` so you can easily edit it.
