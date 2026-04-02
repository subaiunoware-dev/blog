from django.urls import path
from . import views

app_name = "blog"

urlpatterns = [
    path("", views.index, name="index"),
    path("post/<slug:slug>/", views.detail, name="detail"),    # path("post/<int:postid>/", views.fun, name="fun"),
     path("new_urll/", views.new_url_view, name="new_url"),
    path("old_url/", views.old_url_redirect, name="old_url"),
    path("contact",views.contact_viwe,name='contact')
]