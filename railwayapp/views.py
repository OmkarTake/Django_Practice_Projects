from scenario_core.engine import scenario_home, scenario_history
from .models import RailwayReservation

def home(request):
    return scenario_home(request, RailwayReservation, "railwayapp")

def history(request):
    return scenario_history(request, RailwayReservation, "railwayapp")
