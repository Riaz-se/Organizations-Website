from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("activities/", views.activities, name="activities"),
    path("activities/<slug:slug>/", views.activity_detail, name="activity_detail"),
    path("projects/", views.projects, name="projects"),
    path("projects/<slug:slug>/", views.project_detail, name="project_detail"),

    # Gallery
    path("gallery/", views.gallery, name="gallery"),
    path("gallery/<slug:album_slug>/", views.gallery_album_detail, name="gallery_album_detail"),

    path("committee/", views.committee, name="committee"),
    path("news/", views.news, name="news"),
    path("news/<slug:slug>/", views.news_detail, name="news_detail"),
    path("donate/", views.donate, name="donate"),
    path("donation/<str:receipt_no>/", views.donation_status, name="donation_status"),
    path("receipt/<str:receipt_no>/", views.receipt_pdf, name="receipt_pdf"),
    path("contact/", views.contact, name="contact"),
]
