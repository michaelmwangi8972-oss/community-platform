# Development setup

This project uses Django 6.1 and Python 3.12. The `.venv` folder is a local environment for this project; it is ignored by Git and should not be committed.

## First setup (Windows PowerShell)

Run these from the project root in the VS Code terminal:

```powershell
& 'C:\Users\HomePC\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m django startproject config .
```

The first command creates an isolated Python environment. The second installs Django into that environment. The third creates Django's starter project in this repository; `config` holds project settings and `manage.py` is the command-line entry point.

## Start the local development server

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

Open the local address printed by Django in a browser. Stop the server with **Ctrl+C**.

Use the local environment for all Python commands so dependencies stay project-specific. Do not add `.venv`, local databases, credentials, or real member data to Git.
