# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.

# Generated from inspectdb on the MySQL database
# Given that Django can't make a ForeignKey to a table with a composite primary key, and Shift's key is 
# (Shift_ID, Event_ID), I changed the composite key lines and replaced the Shift foreign keys in Picks 
# and AttendanceRecord with plain integer fields

from django.db import models


class AttendanceRecord(models.Model):
    pk = models.CompositePrimaryKey('record_id', 'volunteer')
    record_id = models.IntegerField(db_column='Record_ID')  # Field name made lowercase.
    volunteer = models.ForeignKey('Volunteer', models.DB_CASCADE, db_column='Volunteer_ID')  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=14)  # Field name made lowercase.
    shift_id = models.IntegerField(db_column='Shift_ID', null=True, blank=True)
    event_id = models.IntegerField(db_column='Event_ID', null=True, blank=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ATTENDANCE_RECORD'


class Event(models.Model):
    creator = models.ForeignKey('Organizer', models.DB_CASCADE, db_column='Creator_ID')  # Field name made lowercase.
    event_id = models.IntegerField(db_column='Event_ID', primary_key=True)  # Field name made lowercase.
    title = models.CharField(db_column='Title', max_length=40)  # Field name made lowercase.
    description = models.CharField(db_column='Description', max_length=300, blank=True, null=True)  # Field name made lowercase.
    start_date = models.DateTimeField(db_column='Start_Date')  # Field name made lowercase.
    end_date = models.DateTimeField(db_column='End_Date')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'EVENT'


class Forum(models.Model):
    creator = models.ForeignKey('Organizer', models.DB_CASCADE, db_column='Creator_ID')  # Field name made lowercase.
    permissions = models.CharField(db_column='Permissions', max_length=10)  # Field name made lowercase.
    forum_id = models.IntegerField(db_column='Forum_ID', primary_key=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'FORUM'


class ManagesEvent(models.Model):
    pk = models.CompositePrimaryKey('organizer', 'event')
    organizer = models.ForeignKey('Organizer', models.DB_CASCADE, db_column='Organizer_ID')  # Field name made lowercase.
    event = models.ForeignKey(Event, models.DB_CASCADE, db_column='Event_ID')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MANAGES_EVENT'


class ManagesForum(models.Model):
    pk = models.CompositePrimaryKey('organizer', 'forum')
    organizer = models.ForeignKey('Organizer', models.DB_CASCADE, db_column='Organizer_ID')  # Field name made lowercase.
    forum = models.ForeignKey(Forum, models.DB_CASCADE, db_column='Forum_ID')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MANAGES_FORUM'


class ManagesPosting(models.Model):
    pk = models.CompositePrimaryKey('organizer', 'posting')
    organizer = models.ForeignKey('Organizer', models.DB_CASCADE, db_column='Organizer_ID')  # Field name made lowercase.
    posting = models.ForeignKey('Posting', models.DB_CASCADE, db_column='Posting_ID')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MANAGES_POSTING'


class Message(models.Model):
    pk = models.CompositePrimaryKey('timestamp', 'forum')
    timestamp = models.DateTimeField(db_column='Timestamp')  # Field name made lowercase.
    sender = models.ForeignKey('User', models.DB_SET_NULL, db_column='Sender_ID', blank=True, null=True)  # Field name made lowercase.
    forum = models.ForeignKey(Forum, models.DB_CASCADE, db_column='Forum_ID')  # Field name made lowercase.
    contents = models.CharField(db_column='Contents', max_length=300)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'MESSAGE'


class Organizer(models.Model):
    user = models.OneToOneField('User', models.DB_CASCADE, db_column='User_ID', primary_key=True)  # Field name made lowercase.
    company_name = models.CharField(db_column='Company_Name', max_length=50)  # Field name made lowercase.
    rating = models.IntegerField(db_column='Rating', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ORGANIZER'

    def __str__(self):
        return f"{self.company_name}"


class Picks(models.Model):
    pk = models.CompositePrimaryKey('volunteer', 'shift_id', 'event_id')
    volunteer = models.ForeignKey('Volunteer', models.DB_CASCADE, db_column='Volunteer_ID')  # Field name made lowercase.
    shift_id = models.IntegerField(db_column='Shift_ID')
    event_id = models.IntegerField(db_column='Event_ID')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'PICKS'


class Posting(models.Model):
    creator = models.ForeignKey(Organizer, models.DB_CASCADE, db_column='Creator_ID')  # Field name made lowercase.
    posting_id = models.IntegerField(db_column='Posting_ID', primary_key=True)  # Field name made lowercase.
    title = models.CharField(db_column='Title', max_length=40)  # Field name made lowercase.
    category = models.CharField(db_column='Category', max_length=20, blank=True, null=True)  # Field name made lowercase.
    description = models.CharField(db_column='Description', max_length=300, blank=True, null=True)  # Field name made lowercase.
    start_date = models.DateTimeField(db_column='Start_Date')  # Field name made lowercase.
    end_date = models.DateTimeField(db_column='End_Date')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'POSTING'


class Shift(models.Model):
    pk = models.CompositePrimaryKey('shift_id', 'event')
    shift_id = models.IntegerField(db_column='Shift_ID')  # Field name made lowercase.
    event = models.ForeignKey(Event, models.DB_CASCADE, db_column='Event_ID')  # Field name made lowercase.
    start_time = models.DateTimeField(db_column='Start_Time')  # Field name made lowercase.
    end_time = models.DateTimeField(db_column='End_Time')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'SHIFT'


class User(models.Model):
    user_id = models.IntegerField(db_column='User_ID', primary_key=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', unique=True, max_length=254)  # Field name made lowercase.
    password = models.CharField(db_column='Password', max_length=128)  # Field name made lowercase.
    first_name = models.CharField(db_column='First_Name', max_length=100)  # Field name made lowercase.
    last_name = models.CharField(db_column='Last_Name', max_length=100)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'USER'

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"


class Views(models.Model):
    pk = models.CompositePrimaryKey('volunteer', 'posting')
    volunteer = models.ForeignKey('Volunteer', models.DB_CASCADE, db_column='Volunteer_ID')  # Field name made lowercase.
    posting = models.ForeignKey(Posting, models.DB_CASCADE, db_column='Posting_ID')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'VIEWS'


class Volunteer(models.Model):
    user = models.OneToOneField(User, models.DB_CASCADE, db_column='User_ID', primary_key=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'VOLUNTEER'

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"

