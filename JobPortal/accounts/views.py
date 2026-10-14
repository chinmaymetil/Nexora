
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST
from django.contrib import messages

from .models import CandidateProfile, RecruiterProfile
from .forms import (
    RegisterForm,
    CandidateProfileForm,
    RecruiterProfileForm
)
from jobs.models import Job, Application


# =========================
# Registration
# =========================
def register(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)

        if form.is_valid():
            user = form.save()

            if user.role == 'candidate':
                CandidateProfile.objects.create(
                    user=user,
                    phone=form.cleaned_data['phone'],
                    education=form.cleaned_data['education'],
                    skills=form.cleaned_data['skills'],
                    resume=form.cleaned_data.get('resume')
                )

            elif user.role == 'recruiter':
                RecruiterProfile.objects.create(
                    user=user,
                    company_name=form.cleaned_data['company_name'],
                    designation=form.cleaned_data['designation'],
                    phone=form.cleaned_data['phone']
                )

            login(request, user)

            messages.success(
                request,
                'Registration completed successfully!'
            )

            return redirect('dashboard')

    else:
        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


# =========================
# Login
# =========================
def user_login(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        messages.error(
            request,
            'Invalid username or password.'
        )

    return render(request, 'accounts/login.html')


# =========================
# Dashboard
# =========================
@never_cache
@login_required(login_url='login')
def dashboard(request):

    # Recruiter Dashboard
    if request.user.role == 'recruiter':

        jobs = Job.objects.filter(
            recruiter=request.user
        ).order_by('-created_at')

        total_jobs = jobs.count()

        total_applications = Application.objects.filter(
            job__recruiter=request.user
        ).count()

        pending_applications = Application.objects.filter(
            job__recruiter=request.user,
            status='Pending'
        ).count()

        return render(
            request,
            'accounts/recruiter_dashboard.html',
            {
                'jobs': jobs,
                'total_jobs': total_jobs,
                'total_applications': total_applications,
                'pending_applications': pending_applications,
            }
        )

    # Candidate Dashboard
    elif request.user.role == 'candidate':

        applications = Application.objects.filter(
            candidate=request.user
        ).select_related('job').order_by('-applied_at')

        return render(
            request,
            'accounts/candidate_dashboard.html',
            {
                'applications': applications,
                'total_applications': applications.count(),
            }
        )

    # Invalid role
    messages.error(request, 'Invalid user role.')
    logout(request)

    return redirect('login')


# =========================
# Profile Update
# =========================
@never_cache
@login_required(login_url='login')
def profile(request):

    if request.user.role == 'candidate':

        profile_obj, created = CandidateProfile.objects.get_or_create(
            user=request.user
        )

        form_class = CandidateProfileForm

    elif request.user.role == 'recruiter':

        profile_obj, created = RecruiterProfile.objects.get_or_create(
            user=request.user
        )

        form_class = RecruiterProfileForm

    else:
        messages.error(request, 'Invalid user role.')
        return redirect('dashboard')

    if request.method == 'POST':

        form = form_class(
            request.POST,
            request.FILES,
            instance=profile_obj
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Profile updated successfully!'
            )

            return redirect('profile')

        messages.error(
            request,
            'Please correct the errors below.'
        )

    else:
        form = form_class(instance=profile_obj)

    return render(
        request,
        'accounts/profile.html',
        {
            'form': form,
            'profile_obj': profile_obj,
        }
    )


# =========================
# Logout
# =========================
@never_cache
@require_POST
def user_logout(request):

    logout(request)

    messages.success(
        request,
        'You have been logged out successfully.'
    )

    return redirect('login')
