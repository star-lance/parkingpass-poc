from django.urls import path
from . import views

app_name = "parking"

urlpatterns = [
    path("", views.index, name="index"),
    path("health/", views.health, name="health"),
    path("passes/", views.list_passes, name="list_passes"),
    path("passes/create/", views.create_pass, name="create_pass"),
    path("passes/all/", views.delete_all_passes, name="delete_all_passes"),
    path("passes/<uuid:pass_uuid>/", views.get_pass, name="get_pass"),
    path("passes/<uuid:pass_uuid>/delete/", views.delete_pass, name="delete_pass"),
]
