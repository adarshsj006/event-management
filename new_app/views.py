from datetime import date, timedelta

from django.shortcuts import render
from django.utils import timezone

from new_app.forms import Eventadd
from new_app.models import Events


# Create your views here.

def eventadd(request):
    if request.method == 'POST':
       form = Eventadd(request.POST)
       if form.is_valid():
           form.save()

    form = Eventadd()

    return render(request, 'eventadd.html',{"form":form})


def upcoming_events(request):
    today = timezone.localdate()
    data = Events.objects.filter(date__gt=today).order_by( "date")
    return render(request, 'upcoming events.html', {"data": data})

def home(request):




    return render(request, 'home.html')

def today_event(request):
    today = timezone.now().date()
    events = Events.objects.filter(date=today)

    return render(request, 'today_event.html',{"events": events})


def previous(request):
    today = timezone.now().date()
    events = Events.objects.filter(date__lt=today).order_by("date")

    return render(request, 'previous events.html',{"events": events})


