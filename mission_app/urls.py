from rest_framework.routers import DefaultRouter
from .views import MissionViewSet, TaskViewSet, ParticipationViewSet, AgentViewSet  
router = DefaultRouter()
router.register(r'mission', MissionViewSet)
router.register(r'task', TaskViewSet)
router.register(r'participation', ParticipationViewSet)
router.register(r'agent', AgentViewSet)
urlpatterns = router.urls
