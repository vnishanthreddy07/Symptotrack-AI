from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("chatbot", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="chatlog",
            name="chatbot_reply",
            field=models.TextField(blank=True, default=""),
        ),
        migrations.AddField(
            model_name="chatlog",
            name="event_type",
            field=models.CharField(
                choices=[
                    ("signup", "Signup"),
                    ("login", "Login"),
                    ("logout", "Logout"),
                    ("chat", "Chat"),
                ],
                default="chat",
                max_length=20,
            ),
        ),
        migrations.AddField(
            model_name="chatlog",
            name="success",
            field=models.BooleanField(default=True),
        ),
        migrations.AlterField(
            model_name="chatlog",
            name="advice",
            field=models.TextField(blank=True, default=""),
        ),
        migrations.AlterField(
            model_name="chatlog",
            name="question",
            field=models.TextField(blank=True, default=""),
        ),
    ]
