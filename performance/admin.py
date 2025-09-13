from django.contrib import admin
from .models import Performance

@admin.register(Performance)
class PerformanceAdmin(admin.ModelAdmin):
    list_display = ("employee", "review_date", "score")
    search_fields = ("employee__first_name", "employee__last_name", "employee__email")
    list_filter = ("review_date", "score")
