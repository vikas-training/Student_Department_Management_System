from django.core.validators import RegexValidator
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('departments', '0001_initial'),
    ]

    operations = [
        migrations.AlterField(
            model_name='department',
            name='contact_number',
            field=models.CharField(
                max_length=10,
                validators=[
                    RegexValidator(r'^[0-9]{10}$', 'Enter exactly 10 digits.')
                ],
            ),
        ),
    ]
