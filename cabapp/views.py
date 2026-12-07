from scenario_core.engine import scenario_home, scenario_history
from .models import CabBooking

def home(request):
    return scenario_home(request, CabBooking, "cabapp")

def history(request):
    return scenario_history(request, CabBooking, "cabapp")
