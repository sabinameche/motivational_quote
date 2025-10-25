from django.urls import path
from . import views
urlpatterns = [
    path('about/',views.about_page),
    path('home/',views.home),
    path('contact/',views.contact)
]
