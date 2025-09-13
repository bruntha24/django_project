from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from django.views.generic import RedirectView
from django.http import JsonResponse  # for the API endpoint

# Simple API view to return admin URL
def go_to_admin(request):
    return JsonResponse({
        "message": "Click the link to go to Django Admin",
        "admin_url": "http://localhost:8000/admin/"
    })

schema_view = get_schema_view(
   openapi.Info(
      title="Employee Management API",
      default_version='v1',
      description="API documentation for Employee Management System",
      contact=openapi.Contact(email="your_email@example.com"),
   ),
   public=True,
   permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    # Redirect root URL to admin
    path('', RedirectView.as_view(url='/admin/', permanent=False)),

    # Admin URL
    path('admin/', admin.site.urls),

    # App URLs
    path('api/employees/', include('employees.urls')),
    path('api/departments/', include('departments.urls')),
    path('api/attendance/', include('attendance.urls')),
    path('api/performance/', include('performance.urls')),

    # API endpoint to go to admin
    path('api/go-to-admin/', go_to_admin, name='go-to-admin'),

    # Swagger / Redoc
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),

    # JWT Authentication URLs
    path('api/auth/', include('employees.auth_urls')),  # adjust if your auth_urls.py is in another app
]
