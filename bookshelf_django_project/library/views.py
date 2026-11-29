from django.shortcuts import render, redirect
from django.contrib import messages

# Sample book data. Edit or add dictionaries to change the books on the website.
BOOKS = [
    {
        "id": 1,
        "title": "Python Crash Course",
        "author": "Eric Matthes",
        "category": "Programming",
        "year": 2019,
        "description": "A project-based introduction to programming with Python. Learn the fundamentals and build practical projects step by step.",
        "cover_color": "green",
    },
    {
        "id": 2,
        "title": "Django for Beginners",
        "author": "W. S. Vincent",
        "category": "Web",
        "year": 2022,
        "description": "A hands-on introduction to building web apps with Django: views, templates, models and URL routing step by step.",
        "cover_color": "coral",
    },
    {
        "id": 3,
        "title": "Clean Code",
        "author": "Robert Martin",
        "category": "Programming",
        "year": 2008,
        "description": "A practical guide to writing readable, maintainable and well-organized software.",
        "cover_color": "blue",
    },
    {
        "id": 4,
        "title": "Atomic Habits",
        "author": "James Clear",
        "category": "Self-help",
        "year": 2018,
        "description": "A guide to building good habits, breaking bad ones and making small changes that lead to remarkable results.",
        "cover_color": "green",
    },
    {
        "id": 5,
        "title": "The Pragmatic Programmer",
        "author": "Hunt & Thomas",
        "category": "Programming",
        "year": 1999,
        "description": "A collection of practical tips and principles for becoming a better programmer.",
        "cover_color": "coral",
    },
    {
        "id": 6,
        "title": "Sapiens",
        "author": "Yuval Harari",
        "category": "History",
        "year": 2011,
        "description": "An exploration of the history of humankind, from early humans to the modern world.",
        "cover_color": "blue",
    },
]

def home(request):
    return render(request, "library/home.html", {"featured": BOOKS[:3]})

def book_list(request):
    return render(request, "library/book_list.html", {"books": BOOKS})

def book_detail(request, book_id):
    book = next((item for item in BOOKS if item["id"] == book_id), None)
    if book is None:
        return render(request, "library/not_found.html", status=404)

    if request.method == "POST":
        messages.success(request, f'"{book["title"]}" has been requested successfully!')
        return redirect("book_detail", book_id=book_id)

    return render(request, "library/book_detail.html", {"book": book})

def about(request):
    return render(request, "library/about.html")
