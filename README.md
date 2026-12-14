# Monisha Eswaran – Portfolio (Django + MySQL)

- Frontend: HTML, CSS, JavaScript (Django template + static files)
- Backend: Python, Django
- Database: MySQL (project details and contact messages are stored here)

## Folder structure
```
monisha-portfolio-django/
├── manage.py
├── requirements.txt
├── setup.sql                  creates the MySQL database
├── .env.example               copy to .env and add your MySQL password
├── portfolio_site/            Django settings and urls
├── portfolio/                 the app
│   ├── models.py              Project and ContactMessage tables
│   ├── views.py               home page + /api/contact/
│   ├── admin.py               admin panel setup
│   └── management/commands/seed_projects.py
├── templates/index.html       the website page (projects come from the database)
└── static/                    style.css, script.js, images/ (profile.png), resume.pdf
```

## Run (Windows PowerShell)
1. Create the database once (MySQL Workbench): run the SQL in `setup.sql`.
2. Create a virtual environment and install packages:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and put your MySQL password in it:
   ```
   copy .env.example .env
   ```
4. Create the tables and add the starter projects:
   ```
   python manage.py migrate
   python manage.py seed_projects
   ```
5. Create your admin login:
   ```
   python manage.py createsuperuser
   ```
6. Start the website:
   ```
   python manage.py runserver
   ```
   Open http://127.0.0.1:8000

## Manage content (admin panel)
Open http://127.0.0.1:8000/admin/ and log in.
- **Projects:** add, edit, hide or reorder project cards. Put your GitHub link in each one.
- **Contact messages:** read the messages visitors send.

## Without MySQL (quick test)
Set `DB_ENGINE=sqlite` in `.env`. Everything else is the same.

## Run tests
```
python manage.py test
```
