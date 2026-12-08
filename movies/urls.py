


from django.urls import path
from . import views

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('add/', views.add_movie, name='add_movie'),
    path('delete/<int:id>/', views.delete_movie, name='delete_movie'),
]