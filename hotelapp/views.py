from scenario_core.engine import scenario_home, scenario_history
from .models import HotelReservation

def home(request):
    return scenario_home(request, HotelReservation, "hotelapp")

def history(request):
    return scenario_history(request, HotelReservation, "hotelapp")
