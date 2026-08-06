from django.urls import path
from .views import *

urlpatterns = [
    path('', index, name='home'),
    path('detail/<int:car_id>', detail, name='detail'),
    path('about/', about, name='about'),
]
