from django.shortcuts import render, redirect, get_object_or_404
from .models import Bus

def home(request):
    data = Bus.objects.all()
    return render(request, "home.html", {"data": data})

def insert(request):
    if request.method == "POST":
        Bus.objects.create(
            uname=request.POST["uname"],
            age=request.POST["age"],
            gender=request.POST["gender"],
            start_from=request.POST["start_from"],
            stop_to=request.POST["stop_to"],
            amount=request.POST["amount"]
        )
        return redirect("/")
    return render(request, "insert.html")

def update(request, id):
    bus = get_object_or_404(Bus, id=id)
    if request.method == "POST":
        bus.uname = request.POST["uname"]
        bus.age = request.POST["age"]
        bus.gender = request.POST["gender"]
        bus.start_from = request.POST["start_from"]
        bus.stop_to = request.POST["stop_to"]
        bus.amount = request.POST["amount"]
        bus.save()
        return redirect("/")
    return render(request, "update.html", {"bus": bus})

def delete(request, id):
    bus = get_object_or_404(Bus, id=id)
    bus.delete()
    return redirect("/")
