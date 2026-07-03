from django.shortcuts import render


def home(request):

    return render(request, 'base.html')


def about(request):

    return render(request, 'about.html')


def donate(request):

    return render(request, 'donate.html')

def causes(request):

    return render(request, 'causes.html')

def contact(request):

    return render(request, 'contact.html')