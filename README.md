# CPSC471 Group Project

### Introduction

Voluntool is a centralized online platform that addresses the communication and planning challenges volunteer organizations face. By consolidating scattered communication channels into one place, it lets organizations create and host events and forums, while individual volunteers can join and participate in them. The platform also provides direct messaging channels and tools for tracking volunteer attendance.

Our project uses a combination of Django and React for its framework, utilizing Python as a primary programming language and MySQL for the database framework. The instructions found below covers the required installations and explains how to run the project using the terminal window.

### Instructions

Before running anything, make sure that you have the following installed on your computer:
- Python 3.12 or newer
- MySQL server running locally
- Homebrew for installing MySQL (if needed)
- The SQL file provided in the dropbox (voluntool.sql)

Once you have installed everything listed above, open up a new terminal window and run the following commands. This next part initializes the database using MySQL, so ensure that you have downloaded the `voluntool.sql` file and have it saved in Downloads, or save the path of the file and replace the location in the command to that path.

#### Windows

```
mysql -u root < "%USERPROFILE%\Downloads\voluntool.sql"
```

#### MacOS / Linux

```
mysql -u root < /Users/YOUR NAME/Downloads/voluntool.sql
```

Next, change your current directory to the main project folder "Voluntool" containing the `manage.py` file. Run the following commands:

#### Windows

```
py -m venv .venv
source .venv/Scripts/activate
py -m pip install -r requirements.txt
py manage.py migrate
py manage.py runserver
```

#### MacOS / Linux

```
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py runserver
```

If done correctly, the platform will now be available on your local host. To access it, open a web browser and type `localhost:8000` in the top search bar, then press enter. You should be redirected to the VolunTool site where you can then register for an account. You may stop the program anytime by using CTRL + C in the terminal window.