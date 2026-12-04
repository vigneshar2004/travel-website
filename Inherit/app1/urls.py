from django.urls import path
from .views import home,about,destination,packages,contact,gallery,faq

urlpatterns = [
    path("",home, name='home'),
    path("about/",about, name='about' ),
    path("destination/",destination, name='destination'),
    path("packages/",packages, name='packages'),
    path("contact/",contact, name='contact'),
    path("gallery/",gallery, name='gallery'),
    path("faq/",faq, name='faq'),
]