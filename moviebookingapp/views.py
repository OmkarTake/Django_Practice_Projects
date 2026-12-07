from scenario_core.engine import scenario_home, scenario_history
from .models import MovieBooking

def home(request):
    return scenario_home(request, MovieBooking, "moviebookingapp")

def history(request):
    return scenario_history(request, MovieBooking, "moviebookingapp")
