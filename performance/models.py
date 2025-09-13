from django.db import models
from employees.models import Employee

class Performance(models.Model):
    employee = models.ForeignKey(
        Employee, 
        on_delete=models.CASCADE,
        related_name="performance_records_performance_app"  # UNIQUE!
    )
    review_date = models.DateField(auto_now_add=True)
    score = models.IntegerField()  # example: 1–10
    remarks = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.employee} - {self.score}"
