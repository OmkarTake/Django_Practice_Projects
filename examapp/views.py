from scenario_core.engine import scenario_home, scenario_history
from .models import ExamResult

def home(request):
    return scenario_home(request, ExamResult, "examapp")

def history(request):
    return scenario_history(request, ExamResult, "examapp")
