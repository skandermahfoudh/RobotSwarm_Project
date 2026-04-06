from rest_framework.routers import DefaultRouter
from drone_app.views import DroneViewSet
from .views import DroneViewSet
router = DefaultRouter()
router.register(r'drone', DroneViewSet)
urlpatterns = router.urls
