from django.urls import path
from gt.views import *
app_name='prince'
urlpatterns = [
    path('captain/',captain,name='captain'),
    path('vicecaptain/',vicecaptain,name='vicecaptain'),
]
