from django.db import models
from django.db import models, transaction
from core.models import Event

# Forums for volunteer opportunities
class Forum(models.Model):
    # Enums for permissions, is class because Django has no Enum field type
    class Permissions(models.TextChoices):
        EVERYONE = "everyone", "Everyone"
        ORGANIZERS = "organizers", "Organizers only"

    forum_id = models.AutoField(primary_key=True, db_column="Forum_ID")
    creator = models.ForeignKey(
        "core.Organizer",
        on_delete=models.DB_CASCADE,        # ON DELETE CASCADE
        db_column="Creator_ID",
        related_name="forums",
    )
    permissions = models.CharField(
        max_length=10,
        choices=Permissions.choices,
        db_column="Permissions",         # who can post in the forum
    )

    def event(self):
        return Event.objects.filter(pk=self.forum_id).first()

    def save(self, *args, **kwargs):
        if self.forum_id is None:
            with transaction.atomic():
                last = Forum.objects.select_for_update().order_by("-forum_id").first()
                self.forum_id = (last.forum_id + 1) if last else 1
                super().save(*args, **kwargs)
        else:
            super().save(*args, **kwargs)


    # Saves to the FORUM table in the database
    class Meta:
        db_table = "FORUM"
        managed = False                  # the .sql file builds the table

    def __str__(self):
        return f"Forum {self.forum_id} (created by {self.creator_id})"

# Messages in forums
class Message(models.Model):
    time_stamp = models.DateTimeField(auto_now_add=True)
    sender_id = models.IntegerField()
    forum_id = models.IntegerField()
    content = models.CharField(max_length = 300)

