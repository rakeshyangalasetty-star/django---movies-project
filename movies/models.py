from django.db import models

class Movie(models.Model):
    name = models.CharField(max_length=100)
    release_year = models.IntegerField(default=2000)
    genre = models.CharField(max_length=50, default='Unknown')
    description = models.TextField(blank=True, default='')
    poster = models.ImageField(
        upload_to='movie_posters/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name

