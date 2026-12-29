from rest_framework.routers import DefaultRouter
from .views import TriggerViewSet, TemplateViewSet

router = DefaultRouter()
router.register('triggers', TriggerViewSet)
router.register('templates', TemplateViewSet)

urlpatterns = router.urls