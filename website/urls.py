from django.urls import path

from . import views

urlpatterns = [
    path("", views.page, {"slug": "home"}, name="home"),
    path("set-intro/", views.set_intro, name="set-intro"),
    path("<slug:slug>/", views.page, name="page"),
]
