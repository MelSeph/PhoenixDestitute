from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [("game", "0029_one_crib_choice")]

    operations = [migrations.AddConstraint(
        model_name="lifeevent",
        constraint=models.UniqueConstraint(condition=models.Q(event_type="light_observation"), fields=("playthrough",), name="one_light_observation_per_playthrough"),
    )]
