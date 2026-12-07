from scenario_core.engine import scenario_home, scenario_history
from .models import WalletTransaction

def home(request):
    return scenario_home(request, WalletTransaction, "walletapp")

def history(request):
    return scenario_history(request, WalletTransaction, "walletapp")
