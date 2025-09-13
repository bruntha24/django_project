from django.db import models
from employees.models import Employee

class Attendance(models.Model):
    employee = models.ForeignKey(
        Employee, 
        on_delete=models.CASCADE,
        related_name="attendance_records_attendance_app"  # UNIQUE!
    )
    date = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=[("Present", "Present"), ("Absent", "Absent"), ("Leave", "Leave")],
        default="Present"
    )

    def __str__(self):
        return f"{self.employee} - {self.date} ({self.status})"
