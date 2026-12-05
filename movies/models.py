from django.db import models
from django.core.validators import MinValueValidator

class Movie(models.Model):

    GENRE_CHOICES = [
        ('Action', 'Action'),
        ('Comedy', 'Comedy'),
        ('Drama', 'Drama'),
        ('Horror', 'Horror'),
        ('Other', 'Other'),
    ]

    title = models.CharField(max_length=150)
    genre = models.CharField(
        max_length=20,
        choices=GENRE_CHOICES
    )

    release_year = models.PositiveIntegerField(
        validators=[MinValueValidator(1900)]
    )

    is_watched = models.BooleanField(default=False)
    def __str__(self):
        return self.title
