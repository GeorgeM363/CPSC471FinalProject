Nov 8th: (George)
Added home, about, login, and registration pages
Added MEDIA_URL and MEDIA_ROOT to settings.py to link images

Should add security features: CSRF tokens, password hashing, MFA, input validation, parameterized queries (for sql injections)

Nov 10th: (George)
Created default layout template, migrated default Django migrations

Nov 13th: (George)
Created posts app, can create posts and will list them in decending order

Need to make separate user apps for both volunteers and organizers, give organizers ability to create posts, give volunteers ability to join groups from those posts

Nov 15th: (George)
Added requirements.txt to keep track of dependencies needed
Created users app, user models, and user templates
Migrated login and register pages inside user app

Nov 29th: (George)
Finished user registration
Need to add login features, and storing in MySQL database

Dec 2nd: (Alex)
Created RoleSignUpForm to register users based on different roles. Once they register, they're added to the User and Volunteer/Organizer tables based on the role.
Users log in just using a username and password (username is not saved to the MySQL DB, only Django's default auth_user table)
Added log out button to navbar.

Dec 3rd: (George)
Created button in posts_list page that links to a default post_create page. Only available to organizers that are logged in.
Added checks in users/views.py to check for duplicate usernames and emails during registration

Dec 4th: (Alex)
Added Calendar page using JavaScript FullCalender library to display postings and a volunteer's own shifts if they're logged in. Accessible via navbar
TODO: attach urls to calendar items to direct to postings

Dec 4th: (Saarim)
Added PickShift and DropShift stored procedures through core migration 0002, so run "python manage.py migrate core" after pulling.
Added events page in the core app. Organizers can create events (EVENT, MANAGES_EVENT). Volunteers see the shifts they signed up for at the top of the page.
Added Events link to navbar and set LOGIN_URL so pages that need login redirect to our login page.
Added event detail page that shows an event and its shifts. Organizers can add shifts to their own events (SHIFT). Shift ids are counted per event since SHIFT is a weak entity. Event titles on the events page now link to their event page.
Volunteers can sign up for and cancel shifts on the event page using the PickShift and DropShift stored procedures (PICKS).
Calendar events and shifts now link to their event page.
Added MarkAttendance stored procedure through core migration 0003. It updates a volunteer's attendance for a shift if they already have a record, otherwise it makes a new ATTENDANCE_RECORD row.

Dec 5th:
(George)
Added forum creating during event creation, uses same ID number to associate them together
Added forum_page where different users can chat to each other,
Added Message class to forums, saved with sender_id and timestamp.
Added permissions toggling for owners in their forums

Dec 6th:
(George)
Users can now only view forums of events they signed up for, organizers can only view forums of events they created.

Added link in every forum for its associated event page.

Dec 6th: (Alex)
Added role-based filter buttons to the calendar
Added all shifts to calendar for organizers and their events

Dec 7th: (Saarim)
Added My Events page for organizers that lists their events with the number of shifts and sign ups, plus a link to each event's forum.
Added attendance page for each shift. The organizer who made the event clicks Present/Absent for each volunteer who signed up, which calls the MarkAttendance stored procedure and saves 'attended' or 'did not attend' (ATTENDANCE_RECORD).
Added My History page for volunteers that shows their past shifts and their attendance status.
Added My Events (organizers) and My History (volunteers) links to the navbar.

Dec 7th:
(George)
Users not associated to forums get an HttpResponseForbidden when trying to reach the pages link

Migrated forum and message models

Dec 8th: (Alex)
Merged events-shifts, adding-forums, and event-calendar branches into main.
Added restriction from cancelling/signing up for a shift whose start time already passed.
Added a website icon in layout.html.
Added link to forum within event page for everyone and volunteers' "my history" page (along with small UI fixes for forum links visible to organizers in their "My Events" page).
Added a restriction from creating events before today's date or creating shifts outside of the event date window for organizers.
Added a restriction from adding shifts when the event window has passed for organizers.
Changed colour scheme in UI to match the logo.

Dec 8th: (Saarim)
Styled buttons, form fields and the event/shift cards (.post) so the whole site looks consistent.
Made the layout mobile friendly: navbar stacks on small screens and the forum chat fits the phone width.
Limited page width on big screens and made h2 smaller than h1.
Redid the home page with a welcome section and buttons that change depending on if you're logged out, a volunteer, or an organizer.
Redid the about page with a short intro, "how it works" cards for organizers and volunteers, and a team section.

Dec 9th:
(George)

Added forum deletion
Removed outdated forum creation

Dec 9th: (Caleb) Updated the repository README.md file with introduction and setup instructions.