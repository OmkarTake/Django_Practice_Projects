from scenario_core.engine import scenario_home, scenario_history
from .models import LibraryReturn

def home(request):
    return scenario_home(request, LibraryReturn, "libraryapp")

def history(request):
    return scenario_history(request, LibraryReturn, "libraryapp")
