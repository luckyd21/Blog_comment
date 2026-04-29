from rest_framework.routers import DefaultRouter
from .views import BlogViewSet,CommentViewSet
router = DefaultRouter()
router.register('blog',BlogViewSet)
router.register('comment',CommentViewSet)
urlpatterns = router.urls