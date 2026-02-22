import os

structure = [
    "campus_system",
    "campus_system/services",
    "campus_system/templates",
    "campus_system/static"
]

files = [
    "campus_system/main.py",
    "campus_system/database.py",
    "campus_system/models.py",
    "campus_system/services/analytics.py",
    "campus_system/templates/base.html",
    "campus_system/templates/dashboard.html",
    "campus_system/README.md"
]

for folder in structure:
    os.makedirs(folder, exist_ok=True)

for file in files:
    open(file, "a").close()

print("Project structure created successfully.")