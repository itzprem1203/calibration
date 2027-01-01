from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0028_workorder_location_dates'),
    ]

    operations = [
        migrations.CreateModel(
            name='EnquiryQuoteCounter',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('last_number', models.PositiveIntegerField(default=0)),
            ],
        ),
    ]
