# Name: Robert Depweg
# Class: CIS 218
# Date: 2025-9-26

from django.views.generic import ListView
from .models import Message


class HomePageView(ListView):
    """Home page view"""

    model = Message
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        """Get the context data for the view"""
        context = super().get_context_data(**kwargs)
        print(context)
        return context