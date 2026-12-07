from scenario_core.engine import scenario_home, scenario_history
from .models import SupermarketSale

def home(request):
    return scenario_home(request, SupermarketSale, "supermarketapp")

def history(request):
    return scenario_history(request, SupermarketSale, "supermarketapp")
