from django.shortcuts import render

def home(request):
    return render(request, 'home.html')
def about(request):
    return render(request, 'about.html')
def destination(request):
    return render(request, 'destination.html')
def packages(request):
    return render(request, 'packages.html')
def contact(request):
    return render(request, 'contact.html')
def gallery(request):
    return render(request, 'gallery.html')
def faq(request):
    return render(request, 'faq.html')