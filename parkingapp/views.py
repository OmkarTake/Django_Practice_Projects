from scenario_core.engine import scenario_home, scenario_history
from .models import ParkingRecord

def home(request):
    return scenario_home(request, ParkingRecord, "parkingapp")

def history(request):
    return scenario_history(request, ParkingRecord, "parkingapp")
