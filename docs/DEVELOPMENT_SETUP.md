# Development setup

This project uses Django 6.1 and Python 3.12. The `.venv` folder is a local environment for this project; it is ignored by Git and should not be committed. Install Python 3.12 if it is not already available on your computer.

## First setup (Windows PowerShell)

Run these from the project root in the VS Code terminal:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
```

The first command creates an isolated Python environment. The second installs Django into that environment. The third creates the local database tables from the migrations included in the project.

Create your local administrator account with:

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```

Enter the email, username, and password in the terminal. Keep the password private; do not paste it into chat or commit it to Git. Public sign-up is not enabled.

## Start the local development server

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

Open the local address printed by Django in a browser. Stop the server with **Ctrl+C**.
The admin area is at `/admin/` and is available only to staff accounts.

Use the local environment for all Python commands so dependencies stay project-specific. Do not add `.venv`, local databases, credentials, or real member data to Git.
