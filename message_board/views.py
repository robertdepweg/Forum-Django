from django.views.generic import ListView
from .models import Message


class HomePageView(ListView):
    """Home page view"""

    model = Message
    template_name = "home.html"