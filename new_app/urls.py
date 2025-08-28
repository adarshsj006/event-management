from django.urls import path

from new_app import views

urlpatterns = [
path("", views.home, name="home"),
path("upcoming_events", views.upcoming_events, name="upcoming events"),
path("eventadd", views.eventadd, name="eventadd"),
path("today_event", views.today_event, name="today_event"),
path("previous events", views.previous, name="previous events"),



]