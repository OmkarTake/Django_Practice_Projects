from scenario_core.engine import scenario_home, scenario_history
from .models import FoodOrder

def home(request):
    return scenario_home(request, FoodOrder, "fooddeliveryapp")

def history(request):
    return scenario_history(request, FoodOrder, "fooddeliveryapp")
