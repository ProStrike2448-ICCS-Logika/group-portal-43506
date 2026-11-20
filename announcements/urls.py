from django.urls import path

from . import views


urlpatterns = [
    path("", views.AnnouncementListView.as_view(), name="announcement_list"),
    path(
        "<int:pk>/", views.AnnouncementDetailView.as_view(), name="announcement_detail"
    ),
    path("add/", views.AnnouncementCreateView.as_view(), name="announcement_add"),
    path(
        "delete/<int:pk>/",
        views.AnnouncementDeleteView.as_view(),
        name="announcement_delete",
    ),
    path(
        "update/<int:pk>/",
        views.AnnouncementUpdateView.as_view(),
        name="announcement_update",
    ),
]
