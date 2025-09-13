from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def go_to_admin(request):
    return Response({
        "message": "Click the link to go to Django Admin",
        "admin_url": "http://localhost:8000/admin/"
    })
