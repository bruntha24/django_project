from rest_framework.routers import DefaultRouter
from .views import EmployeeViewSet   # make sure this exists

router = DefaultRouter()
router.register(r'employees', EmployeeViewSet, basename='employee')

urlpatterns = router.urls
