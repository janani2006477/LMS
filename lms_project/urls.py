from django.contrib import admin
from django.urls import path, include
# from learning.views import CourseViewSet   ← already removed
from rest_framework import routers


router = routers.DefaultRouter()
# router.register(r'courses', CourseViewSet)  ← remove or comment this

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('learning.urls')),
]
