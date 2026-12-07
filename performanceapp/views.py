from scenario_core.engine import scenario_home, scenario_history
from .models import EmployeePerformance

def home(request):
    return scenario_home(request, EmployeePerformance, "performanceapp")

def history(request):
    return scenario_history(request, EmployeePerformance, "performanceapp")
