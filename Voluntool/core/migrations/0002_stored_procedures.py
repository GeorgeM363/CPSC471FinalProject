from django.db import migrations

# Stored procedures for shift sign ups

# Volunteer signs up for a shift, only inserts if they haven't already picked it
CREATE_PICK_SHIFT = """
CREATE PROCEDURE PickShift(IN vol_id INT, IN s_id INT, IN e_id INT)
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM PICKS
        WHERE Volunteer_ID = vol_id AND Shift_ID = s_id AND Event_ID = e_id
    ) THEN
        INSERT INTO PICKS (Volunteer_ID, Shift_ID, Event_ID)
        VALUES (vol_id, s_id, e_id);
    END IF;
END
"""

# Volunteer cancels a shift they signed up for
CREATE_DROP_SHIFT = """
CREATE PROCEDURE DropShift(IN vol_id INT, IN s_id INT, IN e_id INT)
BEGIN
    DELETE FROM PICKS
    WHERE Volunteer_ID = vol_id AND Shift_ID = s_id AND Event_ID = e_id;
END
"""


class Migration(migrations.Migration):
    dependencies = [
        ('core', '0001_initial'),
    ]
    operations = [
        # second argument is what runs if i ever undo this migration
        migrations.RunSQL(CREATE_PICK_SHIFT, "DROP PROCEDURE IF EXISTS PickShift;"),
        migrations.RunSQL(CREATE_DROP_SHIFT, "DROP PROCEDURE IF EXISTS DropShift;"),
    ]