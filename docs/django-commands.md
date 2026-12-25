# Virtual environment, pip and Django commands

Commands for setting up a Django project, in the order they are usually needed.

## Virtual environment

A virtual environment keeps the packages of one project apart from other projects. Create it in the project folder:

```bash
python3 -m venv venv
```

Then activate it. This has to be done again in every new terminal.

| System | Command |
|---|---|
| Linux and macOS | `source venv/bin/activate` |
| Windows, Git Bash | `source venv/Scripts/activate` |
| Windows, PowerShell | `venv\Scripts\Activate.ps1` |

## Starting a project

```bash
python3 -m pip install Django             # install Django
python3 -m django --version               # check the version
django-admin startproject config .        # create a project in the current folder
python3 manage.py startapp my_app         # create an app
python3 manage.py runserver               # start the local server
```

Add the new app to `INSTALLED_APPS` in `config/settings.py`. Until then `makemigrations` can't find it.

## Database and admin

```bash
python3 manage.py makemigrations my_app   # write migrations after changing models
python3 manage.py migrate                 # apply the migrations to the database
python3 manage.py createsuperuser         # create a login for the admin site
python3 manage.py shell                   # open a Python shell with the project loaded
```

## requirements.txt

```bash
pip3 freeze > requirements.txt            # save the installed packages to the file
pip3 install -r requirements.txt          # install every package listed in the file
```

## Useful packages

| Package | What it does | Install |
|---|---|---|
| [Django](https://www.djangoproject.com/) | the web framework itself | `python3 -m pip install Django` |
| [Django Jazzmin](https://django-jazzmin.readthedocs.io/) | a theme for the admin site | `python3 -m pip install -U django-jazzmin` |
| [Django Cleanup](https://github.com/un1t/django-cleanup) | deletes old uploaded files | `python3 -m pip install -U django-cleanup` |
| [Django Hitcount](https://django-hitcount.readthedocs.io/) | counts page views | `python3 -m pip install -U django-hitcount` |
| [Pillow](https://pillow.readthedocs.io/) | works with images, needed for `ImageField` | `python3 -m pip install -U Pillow` |
| [Django CKEditor 5](https://github.com/hvlads/django-ckeditor-5) | a rich text editor for forms | `python3 -m pip install -U django-ckeditor-5` |
