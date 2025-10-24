from django.urls import path
from . import views

urlpatterns = [
    path('show-posts/', views.show_posts, name='show_posts'),
]
