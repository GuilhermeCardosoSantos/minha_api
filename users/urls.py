from django.urls import path, include
from rest_framework import routers
from .views import UserViewSet, PublicUserCreateViewSet

router = routers.DefaultRouter()
router.register(r'private', UserViewSet, basename='private-user')  # rota protegida
router.register(r'public', PublicUserCreateViewSet, basename='public-user')  # rota pública

urlpatterns = [
    path('', include(router.urls)),
]
