from django.shortcuts import render
from .models import FloodArea, Alert, SafetyTip, EmergencyContact

def home(request):
    alerts = Alert.objects.order_by('-created_at')[:5]
    return render(request, 'index.html', {'alerts': alerts})


def areas(request):
    areas = FloodArea.objects.all()
    return render(request, 'areas.html', {'areas': areas})


def alerts_view(request):
    alerts = Alert.objects.all()
    return render(request, 'alerts.html', {'alerts': alerts})


def tips(request):
    tips = SafetyTip.objects.all()
    return render(request, 'tips.html', {'tips': tips})


def contacts(request):
    contacts = EmergencyContact.objects.all()
    return render(request, 'contacts.html', {'contacts': contacts})