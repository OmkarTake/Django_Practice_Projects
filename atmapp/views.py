from scenario_core.engine import scenario_home, scenario_history
from .models import ATMTransaction

def home(request):
    return scenario_home(request, ATMTransaction, "atmapp")

def history(request):
    return scenario_history(request, ATMTransaction, "atmapp")
