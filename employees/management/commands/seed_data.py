from django.core.management.base import BaseCommand
from employees.models import Department, Employee, Attendance, Performance
from django.utils import timezone
import random


class Command(BaseCommand):
    help = "Seed database with demo data"

    def handle(self, *args, **kwargs):
        self.stdout.write("Seeding data...")

        # Clear existing data
        Performance.objects.all().delete()
        Attendance.objects.all().delete()
        Employee.objects.all().delete()
        Department.objects.all().delete()

        # Departments
        departments = ["HR", "Finance", "Engineering", "Sales"]
        dept_objs = []
        for d in departments:
            dept = Department.objects.create(name=d)
            dept_objs.append(dept)

        # Employees
        employees = []
        for i in range(5):
            emp = Employee.objects.create(
                first_name=f"Emp{i}",
                last_name="Test",
                email=f"emp{i}@company.com",
                department=random.choice(dept_objs),
                hire_date=timezone.now().date()
            )
            employees.append(emp)

        # Attendance
        for emp in employees:
            for j in range(5):  # last 5 days
                Attendance.objects.create(
                    employee=emp,
                    date=timezone.now().date() - timezone.timedelta(days=j),
                    status=random.choice(["Present", "Absent", "Leave"])
                )

        # Performance
        for emp in employees:
            Performance.objects.create(
                employee=emp,
                review_date=timezone.now().date(),
                score=random.randint(1, 10),
                remarks="Good performance" if random.choice([True, False]) else "Needs improvement"
            )

        self.stdout.write(self.style.SUCCESS("Seeding complete!"))
