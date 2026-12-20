from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home),
    path("login/", views.login_view),
    path("register/", views.register_view),
    path("logout/", views.logout_view),
    path("my/", views.my_events),
    path("manage/", views.admin_dash),
    path("api/events/", views.api_events),
    path("api/events/<int:pk>/", views.api_event),
    path("api/events/<int:pk>/register/", views.api_register),
]
