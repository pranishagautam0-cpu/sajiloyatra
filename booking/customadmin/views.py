from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.http import HttpResponseRedirect
from django.db.models import Sum
from django.contrib.auth.decorators import login_required

from .models import Tour, Booking, Hotel, Payment


def admin_login(request):

    if request.user.is_authenticated:
        return redirect('admin_dashboard')

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not User.objects.filter(username=username).exists():
            messages.error(request, "Account not found")
            return redirect("admin_login")

        user = authenticate(username=username, password=password)

        if user and user.is_superuser:
            login(request, user)
            return redirect('admin_dashboard')

        messages.error(request, "Invalid password or not an admin")

    return render(request, "customadmin/login.html")


@login_required
def admin_dashboard(request):

    if not request.user.is_superuser:
        return redirect("admin_login")

    data = {
        "total_users": User.objects.count(),
        "total_tours": Tour.objects.count(),
        "total_bookings": Booking.objects.count(),
        "total_revenue": Booking.objects.aggregate(total=Sum("amount"))["total"] or 0,
        "recent_bookings": Booking.objects.order_by("-created_at")[:10],
    }

    return render(request, "customadmin/dashboard.html", data)


@login_required
def manage_tours(request):

    tours = Tour.objects.all()

    return render(request, "customadmin/tours.html", {"tours": tours})


@login_required
def manage_bookings(request):

    bookings = Booking.objects.select_related("tourist", "tour")

    return render(request, "customadmin/bookings.html", {"bookings": bookings})


@login_required
def manage_hotels(request):

    hotels = Hotel.objects.all()

    return render(request, "customadmin/hotels.html", {"hotels": hotels})


@login_required
def manage_payments(request):

    payments = Payment.objects.select_related("booking")

    return render(request, "customadmin/payments.html", {"payments": payments})


def admin_logout(request):
    logout(request)
    return redirect("admin_login")