from django.conf import settings
from rest_framework.routers import DefaultRouter, SimpleRouter
from properties.views import PropertyViewSet, NeighborhoodViewSet 
from backend.users.api.views import UserViewSet

if settings.DEBUG:
    router = DefaultRouter()
else:
    router = SimpleRouter()

# Register routes
router.register("users", UserViewSet)
router.register("properties", PropertyViewSet)
router.register("neighborhoods", NeighborhoodViewSet, basename="neighborhood") 

app_name = "api"
urlpatterns = router.urls