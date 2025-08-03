from django.urls import path
from . views import *



urlpatterns = [
    path('', home, name = 'home'),
    path('event/create/', create_event, name = 'create_event'),
    path('event/<int:pk>', event_detail, name = 'event_detail'),

    
]
