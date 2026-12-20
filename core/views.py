import json
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import Event, Registration


def home(request):
    return render(request, "index.html")


def api_events(request):
    data = [{"id": e.id, "title": e.title, "location": e.location,
             "date": e.date.isoformat(), "seats": e.seats,
             "taken": e.registrations.count()} for e in Event.objects.order_by("date")]
    return JsonResponse({"events": data})


def api_event(request, pk):
    e = get_object_or_404(Event, pk=pk)
    return JsonResponse({"id": e.id, "title": e.title, "description": e.description,
                         "location": e.location, "date": e.date.isoformat(),
                         "seats": e.seats, "taken": e.registrations.count()})


@require_POST
@login_required
def api_register(request, pk):
    e = get_object_or_404(Event, pk=pk)
    Registration.objects.get_or_create(event=e, user=request.user)
    return JsonResponse({"ok": True, "taken": e.registrations.count()})


@login_required
def my_events(request):
    regs = Registration.objects.filter(user=request.user).select_related("event")
    return render(request, "my_events.html", {"regs": regs})


def login_view(request):
    error = ""
    if request.method == "POST":
        u = authenticate(request, username=request.POST["username"], password=request.POST["password"])
        if u:
            login(request, u); return redirect("/")
        error = "ឈ្មោះ ឬ លេខសម្ងាត់មិនត្រឹមត្រូវ"
    return render(request, "login.html", {"error": error})


def register_view(request):
    error = ""
    if request.method == "POST":
        un, pw = request.POST["username"], request.POST["password"]
        if User.objects.filter(username=un).exists():
            error = "ឈ្មោះនេះមានរួចហើយ"
        else:
            user = User.objects.create_user(username=un, password=pw)
            login(request, user); return redirect("/")
    return render(request, "register.html", {"error": error})


def logout_view(request):
    logout(request); return redirect("/")


@login_required
def admin_dash(request):
    if not request.user.is_staff:
        return redirect("/")
    if request.method == "POST":
        Event.objects.create(title=request.POST["title"], description=request.POST["description"],
                             location=request.POST["location"], date=request.POST["date"],
                             seats=int(request.POST["seats"]))
        return redirect("/manage/")
    return render(request, "admin_dash.html", {"events": Event.objects.order_by("date")})
