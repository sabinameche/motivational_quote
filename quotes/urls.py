from django.urls import path
from . import views
urlpatterns = [
    path('about/',views.about_page,name="about"),
    path('home/',views.home),
    path('contact/',views.contact,name="contact")
]
