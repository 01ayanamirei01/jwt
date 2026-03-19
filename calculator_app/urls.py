from django.urls import include, path
from rest_framework.routers import DefaultRouter
from calculator_app.views import OperationHistoryViewSet, calculator_page

router = DefaultRouter()
router.register("operations", OperationHistoryViewSet, basename="operations")

urlpatterns = [
    path("", calculator_page, name="calculator_home"),
    path("api/", include(router.urls)),
]
