from scenario_core.engine import scenario_home, scenario_history
from .models import EmployeeSalary

def home(request):
    return scenario_home(request, EmployeeSalary, "employee_salary_app")

def history(request):
    return scenario_history(request, EmployeeSalary, "employee_salary_app")
