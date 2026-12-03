Nov 8th:
Added home, about, login, and registration pages
Added MEDIA_URL and MEDIA_ROOT to settings.py to link images

Should add security features: CSRF tokens, password hashing, MFA, input validation, parameterized queries (for sql injections)

Nov 10th:
Created default layout template, migrated default Django migrations

Nov 13th:
Created posts app, can create posts and will list them in decending order

Need to make separate user apps for both volunteers and organizers, give organizers ability to create posts, give volunteers ability to join groups from those posts

Nov 15th:
Added requirements.txt to keep track of dependencies needed
Created users app, user models, and user templates
Migrated login and register pages inside user app

Nov 29th:
Finished user registration
Need to add login features, and storing in MySQL database

Dec 2nd: (Alex)
Created RoleSignUpForm to register users based on different roles. Once they register, they're added to the User and Volunteer/Organizer tables based on the role.
Users log in just using a username and password (username is not saved to the MySQL DB, only Django's default auth_user table)
Added log out button to navbar.