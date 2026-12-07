from django.db import models
from django.core.serializers.json import DjangoJSONEncoder

class EmployeeSalary(models.Model):
    title = models.CharField(max_length=160, default="Employee Attendance and Salary Calculator")
    data = models.JSONField(default=dict, encoder=DjangoJSONEncoder)
    result = models.JSONField(default=dict, encoder=DjangoJSONEncoder)
    total_amount = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} #{self.pk}"
