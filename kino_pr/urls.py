from django.urls import path
from .views import home, kino_detail

urlpatterns = [
    path('', home, name='home'),
    path('kino/<int:pk>/', kino_detail, name='kino_detail'),
]
