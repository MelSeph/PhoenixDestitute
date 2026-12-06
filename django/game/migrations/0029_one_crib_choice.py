from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [("game", "0028_unique_welcome_event")]

    operations = [migrations.AddConstraint(
        model_name="lifeevent",
        constraint=models.UniqueConstraint(condition=models.Q(event_type="crib_choice"), fields=("playthrough",), name="one_crib_choice_per_playthrough"),
    )]
