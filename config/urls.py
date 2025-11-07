from django.contrib import admin
from django.urls import path, include
from estufa.views import LeiuraViewSet, AlertViewSet
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'leituras', LeiuraViewSet)
router.register(r'alertas', AlertViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
]
