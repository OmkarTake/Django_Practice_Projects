from scenario_core.engine import scenario_home, scenario_history
from .models import CourierShipment

def home(request):
    return scenario_home(request, CourierShipment, "courierapp")

def history(request):
    return scenario_history(request, CourierShipment, "courierapp")
