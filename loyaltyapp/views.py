from scenario_core.engine import scenario_home, scenario_history
from .models import LoyaltyAccount

def home(request):
    return scenario_home(request, LoyaltyAccount, "loyaltyapp")

def history(request):
    return scenario_history(request, LoyaltyAccount, "loyaltyapp")
