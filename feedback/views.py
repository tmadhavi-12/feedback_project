from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .models import Feedback, Subject

# 🔹 Home
from django.contrib import messages   # 👈 add this at top

def home(request):
    subjects = Subject.objects.all()

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject_id = request.POST.get('subject')
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')

        subject = None
        if subject_id:
            try:
                subject = Subject.objects.get(id=subject_id)
            except Subject.DoesNotExist:
                subject = None

        Feedback.objects.create(
            name=name,
            email=email,
            subject=subject,
            rating=rating,
            comment=comment
        )

        messages.success(request, "Feedback submitted successfully!")  # 👈 HERE

        return redirect('home')

    return render(request, 'home.html', {'subjects': subjects})

# 🔹 Login
def faculty_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'login.html')


# 🔹 Dashboard
@login_required
def dashboard(request):
    feedbacks = Feedback.objects.all()
    return render(request, 'dashboard.html', {'feedbacks': feedbacks})