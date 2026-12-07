from scenario_core.engine import scenario_home, scenario_history
from .models import BankTransaction

def home(request):
    return scenario_home(request, BankTransaction, "bankanalysisapp")

def history(request):
    return scenario_history(request, BankTransaction, "bankanalysisapp")
