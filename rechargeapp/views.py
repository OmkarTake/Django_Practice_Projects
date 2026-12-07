from scenario_core.engine import scenario_home, scenario_history
from .models import Recharge

def home(request):
    return scenario_home(request, Recharge, "rechargeapp")

def history(request):
    return scenario_history(request, Recharge, "rechargeapp")
