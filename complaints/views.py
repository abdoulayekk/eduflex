from functools import wraps

from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User

from .forms import StudentSignUpForm, ComplaintForm, ResponseForm
from .models import Profile, Complaint, Response


# ---------- helpers ----------

def student_required(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated or not hasattr(request.user, 'profile') or not request.user.profile.is_student:
            messages.error(request, "Please log in as a student to access that page.")
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return _wrapped


def teacher_required(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated or not hasattr(request.user, 'profile') or not request.user.profile.is_teacher:
            messages.error(request, "Please log in as a teacher to access that page.")
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return _wrapped


# ---------- public pages ----------

def home(request):
    answered = Complaint.objects.filter(status='answered').select_related('response')[:6]
    return render(request, 'complaints/home.html', {'answered': answered})


def public_complaints(request):
    """Everyone can browse answered complaints, but the student's name is
    only revealed to logged-in teachers."""
    can_see_names = (
        request.user.is_authenticated
        and hasattr(request.user, 'profile')
        and request.user.profile.is_teacher
    )
    answered = Complaint.objects.filter(status='answered').select_related('response', 'student')
    return render(request, 'complaints/public_complaints.html', {
        'answered': answered,
        'can_see_names': can_see_names,
    })


# ---------- auth ----------

def student_signup(request):
    if request.method == 'POST':
        form = StudentSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user, role='student')
            login(request, user)
            messages.success(request, "Welcome to EduFlex! Your account has been created.")
            return redirect('student_dashboard')
    else:
        form = StudentSignUpForm()
    return render(request, 'complaints/student_signup.html', {'form': form})


def student_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if hasattr(user, 'profile') and user.profile.is_student:
                login(request, user)
                return redirect('student_dashboard')
            messages.error(request, "This account is not registered as a student.")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'complaints/student_login.html', {'form': form})


def teacher_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if hasattr(user, 'profile') and user.profile.is_teacher:
                login(request, user)
                return redirect('teacher_dashboard')
            messages.error(request, "This account is not registered as a teacher.")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'complaints/teacher_login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('home')


# ---------- student area ----------

@student_required
def student_dashboard(request):
    if request.method == 'POST':
        form = ComplaintForm(request.POST)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.student = request.user
            complaint.save()
            messages.success(request, "Your complaint has been submitted.")
            return redirect('student_dashboard')
    else:
        form = ComplaintForm()

    my_complaints = Complaint.objects.filter(student=request.user).select_related('response')
    return render(request, 'complaints/student_dashboard.html', {
        'form': form,
        'my_complaints': my_complaints,
    })


# ---------- teacher area ----------

@teacher_required
def teacher_dashboard(request):
    pending = Complaint.objects.filter(status='pending')
    answered = Complaint.objects.filter(status='answered').select_related('response')
    return render(request, 'complaints/teacher_dashboard.html', {
        'pending': pending,
        'answered': answered,
    })


@teacher_required
def complaint_respond(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)
    existing_response = getattr(complaint, 'response', None)

    if request.method == 'POST':
        form = ResponseForm(request.POST, instance=existing_response)
        if form.is_valid():
            response = form.save(commit=False)
            response.complaint = complaint
            response.teacher = request.user
            response.save()
            complaint.status = 'answered'
            complaint.save()
            messages.success(request, "Your response has been posted.")
            return redirect('teacher_dashboard')
    else:
        form = ResponseForm(instance=existing_response)

    return render(request, 'complaints/complaint_detail.html', {
        'complaint': complaint,
        'form': form,
        'can_see_names': True,
    })


@login_required
def my_complaint_detail(request, pk):
    """A student viewing the detail of one of their own complaints."""
    complaint = get_object_or_404(Complaint, pk=pk, student=request.user)
    return render(request, 'complaints/complaint_detail.html', {
        'complaint': complaint,
        'form': None,
        'can_see_names': True,
        'read_only': True,
    })
