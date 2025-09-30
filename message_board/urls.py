# Name: Robert Depweg
# Class: CIS 218
# Date: 2025-9-26

from django.urls import path
from .views import HomePageView

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
]