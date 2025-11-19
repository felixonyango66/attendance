
from time import localtime
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages, auth
from django.contrib.auth.decorators import login_required
from .models import ClientProfile  # ✅ Import the profile model
from django.utils.timezone import localdate
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Appointment, ClientProfile
from django.contrib.auth.decorators import user_passes_test


# Public landing page — no login required
def index(request):
    return render(request, 'index.html')


# Registration view
def register(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        # Password check
        if password != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        # Check if email already registered
        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered")
            return redirect('login')

        # Create user
        user = User.objects.create_user(username=email, email=email, password=password, first_name=fullname)
        user.save()

        # Save phone number in profile
        ClientProfile.objects.create(user=user, phone=phone)

        messages.success(request, "Registration successful. Please login.")
        return redirect('login')

    return render(request, 'register.html')


# Login view
def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = auth.authenticate(request, username=email, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid email or password")
            return redirect('login')

    return render(request, 'login.html')


# Logout
def logout_view(request):
    auth.logout(request)
    messages.info(request, "Logged out successfully.")
    return redirect('index')


# Home/dashboard (requires login)
@login_required(login_url='login')
def home(request):
    return render(request, 'home.html')


def book_appointment(request):
    if request.method == 'POST':
        doctor = request.POST.get('doctor')
        date = request.POST.get('date')
        time = request.POST.get('time')
        reason = request.POST.get('reason')

        # Basic validation could be improved here
        if not all([doctor, date, time, reason]):
            messages.error(request, "Please fill in all fields.")
            return redirect('book_appointment')

        # Save appointment to DB (you'll need an Appointment model - not included here)
        # For example:
        # Appointment.objects.create(user=request.user, doctor=doctor, date=date, time=time, reason=reason)

        messages.success(request, f"Appointment booked with {doctor} on {date} at {time}.")
        return redirect('home')

    return render(request, 'book_appointment.html', {'today_date': localtime()})


def consultation(request):
    if not request.user.is_authenticated:
        return redirect('register')

    if request.method == 'POST':
        # You can later save this data in a Consultation model
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        preferred_doctor = request.POST.get('preferred_doctor')
        consultation_type = request.POST.get('consultation_type')
        date = request.POST.get('date')
        symptoms = request.POST.get('symptoms')

        messages.success(request, f"Consultation request submitted for {date}.")
        return redirect('home')

    return render(request, 'consultation.html', {'today_date': localdate()})



def fitness(request):
    return render(request, 'fitness_dashboard.html')

def drug_delivery_view(request):
    return render(request, 'drug_delivery.html')

def marketing_view(request):
    return render(request, 'marketing.html')


@login_required(login_url='login')
def profile(request):
    try:
        profile = ClientProfile.objects.get(user=request.user)
    except ClientProfile.DoesNotExist:
        profile = None
    return render(request, 'profile.html', {'profile': profile})



@login_required(login_url='login')
def help_surport(request):
    return render(request, 'help_surport.html')

def is_admin(user):
    return user.is_staff

@user_passes_test(is_admin, login_url='login')
def admin_dashboard(request):
    total_users = User.objects.count()
    total_appointments = Appointment.objects.count()
    upcoming_appointments = Appointment.objects.order_by('date', 'time')[:5]
    total_profiles = ClientProfile.objects.count()

    context = {
        'total_users': total_users,
        'total_appointments': total_appointments,
        'upcoming_appointments': upcoming_appointments,
        'total_profiles': total_profiles,
    }

    return render(request, 'admin_dashboard.html', context)





def payment_page(request):
    context = {
        "drug_name": "Paracetamol 500mg",
        "quantity": 2,
        "amount": 300
    }
    return render(request, "payment.html", context)


def payment_success(request):
    return render(request, "payment_success.html")
