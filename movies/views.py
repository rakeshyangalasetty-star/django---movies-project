from django.shortcuts import render, redirect
from .models import Movie


def movie_list(request):
    movies = Movie.objects.all()
    return render(request, 'movies/movies.html', {
        'movies': movies
    })


def add_movie(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        release_year = request.POST.get('release_year')
        genre = request.POST.get('genre')
        description = request.POST.get('description')
        poster = request.FILES.get('poster')

        Movie.objects.create(
            name=name,
            release_year=release_year,
            genre=genre,
            description=description,
            poster=poster
        )

        return redirect('movie_list')

    return render(request, 'movies/add_movie.html')


def delete_movie(request, id):
    movie = Movie.objects.get(id=id)
    movie.delete()
    return redirect('movie_list')