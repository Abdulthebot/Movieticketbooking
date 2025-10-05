from django.shortcuts import render
from django.http import HttpResponse
from .models import Movie, Show, Booking

def home(request):
    movies = Movie.objects.all()
    return render(request, 'booking/home.html', {'movies': movies})
