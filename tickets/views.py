from django.views.generic import DetailView, ListView

from .models import Ticket


class TicketListView(ListView):
    model = Ticket
    ordering = ["-created_at"]


class TicketDetailView(DetailView):
    model = Ticket
