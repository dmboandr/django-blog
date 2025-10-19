from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path("", views.post_list, name="post_list"),
    path("tag/<slug:tag_slug>/", views.post_list, name="post_list_by_tag"),

    path("<int:year>/<int:month>/<int:day>/<slug:slug>/",
         views.post_detail,
         name="post_detail"),

    path("surprise/", views.surprise),

    path("<int:post_id>/share/", views.post_share, name="post_share"),
    path("<int:post_id>/comment/", views.post_comment, name="post_comment"),


]
