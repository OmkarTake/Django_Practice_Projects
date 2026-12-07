from scenario_core.engine import scenario_home, scenario_history
from .models import InventoryOrder

def home(request):
    return scenario_home(request, InventoryOrder, "inventoryapp")

def history(request):
    return scenario_history(request, InventoryOrder, "inventoryapp")
