from django.core.validators import RegexValidator
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('students', '0001_initial'),
        ('departments', '0002_ascii_phone_number'),
    ]

    operations = [
        migrations.AlterField(
            model_name='student',
            name='phone_number',
            field=models.CharField(
                max_length=10,
                validators=[
                    RegexValidator(r'^[0-9]{10}$', 'Enter exactly 10 digits.')
                ],
            ),
        ),
        migrations.AlterField(
            model_name='student',
            name='student_status',
            field=models.CharField(
                choices=[
                    ('Active', 'Active'),
                    ('Inactive', 'Inactive'),
                    ('Graduated', 'Graduated'),
                ],
                max_length=10,
            ),
        ),
    ]
