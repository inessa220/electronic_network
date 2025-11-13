from django.urls import path, include
from rest_framework.routers import DefaultRouter

from electronics_network.views import NetworkViewSet

router = DefaultRouter()
router.register(r'networks', NetworkViewSet)

urlpatterns = [path('api/', include(router.urls))]
