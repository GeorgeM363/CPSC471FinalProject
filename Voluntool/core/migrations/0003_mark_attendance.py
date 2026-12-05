from django.db import migrations

# Marks a volunteer as attended/did not attend for a shift
#if they already have a record for that shift it gets updated, otherwise a new record is made
# Record_ID is only unique per volunteer (composite key with Volunteer_ID) so I find their biggest one and add 1
CREATE_MARK_ATTENDANCE = """
CREATE PROCEDURE MarkAttendance(IN vol_id INT, IN s_id INT, IN e_id INT, IN new_status VARCHAR(14))
BEGIN
    DECLARE new_id INT;

    IF EXISTS (
        SELECT 1 FROM ATTENDANCE_RECORD
        WHERE Volunteer_ID = vol_id AND Shift_ID = s_id AND Event_ID = e_id
    ) THEN
        UPDATE ATTENDANCE_RECORD
        SET Status = new_status
        WHERE Volunteer_ID = vol_id AND Shift_ID = s_id AND Event_ID = e_id;
    ELSE
        SELECT IFNULL(MAX(Record_ID), 0) + 1 INTO new_id
        FROM ATTENDANCE_RECORD WHERE Volunteer_ID = vol_id;

        INSERT INTO ATTENDANCE_RECORD (Record_ID, Volunteer_ID, Status, Shift_ID, Event_ID)
        VALUES (new_id, vol_id, new_status, s_id, e_id);
    END IF;
END
"""
class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_stored_procedures'),
    ]
    operations = [
        # second argument is what runs if i ever undo this migration
        migrations.RunSQL(CREATE_MARK_ATTENDANCE, "DROP PROCEDURE IF EXISTS MarkAttendance;"),
    ]