from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=200)
    duration = models.IntegerField()  # in minutes
    description = models.TextField()

    def __str__(self):
        return self.title

class Booking(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    user_name = models.CharField(max_length=100)
    seats = models.IntegerField()
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user_name} - {self.movie.title}"
