
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.views.decorators.http import require_POST

from accounts.models import CandidateProfile
from .models import Job, Application
from .forms import JobForm


def home(request):
    jobs = Job.objects.filter(
        is_active=True
    ).order_by('-created_at')[:6]

    return render(request, 'home.html', {'jobs': jobs})


@login_required
def post_job(request):
    if request.user.role != 'recruiter':
        messages.error(request, 'Only recruiters can post jobs.')
        return redirect('dashboard')

    if request.method == 'POST':
        form = JobForm(request.POST)

        if form.is_valid():
            job = form.save(commit=False)
            job.recruiter = request.user
            job.save()

            messages.success(request, 'Job posted successfully!')
            return redirect('job_list')
    else:
        form = JobForm()

    return render(request, 'jobs/post_job.html', {'form': form})


def job_list(request):
    jobs = Job.objects.filter(is_active=True)

    query = request.GET.get('q', '').strip()
    location = request.GET.get('location', '').strip()

    if query:
        jobs = jobs.filter(
            Q(title__icontains=query) |
            Q(company_name__icontains=query) |
            Q(skills_required__icontains=query) |
            Q(description__icontains=query)
        )

    if location:
        jobs = jobs.filter(location__icontains=location)

    jobs = jobs.order_by('-created_at')

    return render(request, 'jobs/job_list.html', {
        'jobs': jobs,
        'query': query,
        'location': location,
    })

@login_required
def job_detail(request, job_id):
    job = get_object_or_404(
        Job,
        id=job_id,
        is_active=True
    )

    return render(request, 'jobs/job_detail.html', {'job': job})


@login_required
def apply_job(request, job_id):
    if request.method != 'POST':
        return redirect('job_detail', job_id=job_id)

    if request.user.role != 'candidate':
        messages.error(request, 'Only candidates can apply for jobs.')
        return redirect('job_detail', job_id=job_id)

    job = get_object_or_404(
        Job,
        id=job_id,
        is_active=True
    )

    application, created = Application.objects.get_or_create(
        job=job,
        candidate=request.user
    )

    if created:
        messages.success(
            request,
            'Application submitted successfully!'
        )
    else:
        messages.warning(
            request,
            'You have already applied for this job.'
        )

    return redirect('job_detail', job_id=job_id)


@login_required
def my_applications(request):
    if request.user.role != 'candidate':
        messages.error(
            request,
            'Only candidates can view applications.'
        )
        return redirect('dashboard')

    applications = Application.objects.filter(
        candidate=request.user
    ).select_related('job').order_by('-applied_at')

    return render(request, 'jobs/my_applications.html', {
        'applications': applications
    })


@login_required
def manage_applicants(request, job_id):
    if request.user.role != 'recruiter':
        messages.error(
            request,
            'Only recruiters can manage applicants.'
        )
        return redirect('dashboard')

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=request.user
    )

    applications = Application.objects.filter(
        job=job
    ).select_related('candidate').order_by('-applied_at')

    # Get profiles belonging to the candidates who applied
    candidate_profiles = CandidateProfile.objects.filter(
        user_id__in=applications.values_list(
            'candidate_id',
            flat=True
        )
    )

    # Map each candidate's user ID to their profile
    profile_dict = {
        profile.user_id: profile
        for profile in candidate_profiles
    }

    # Attach each profile to its application
    for application in applications:
        application.candidate_profile = profile_dict.get(
            application.candidate_id
        )

    # Update application status
    if request.method == 'POST':
        application_id = request.POST.get('application_id')
        new_status = request.POST.get('status')

        allowed_statuses = [
            value for value, label in Application.STATUS_CHOICES
        ]

        application = get_object_or_404(
            Application,
            id=application_id,
            job=job
        )

        if new_status in allowed_statuses:
            application.status = new_status
            application.save(update_fields=['status'])

            messages.success(
                request,
                'Application status updated successfully!'
            )
        else:
            messages.error(
                request,
                'Invalid application status.'
            )

        return redirect(
            'manage_applicants',
            job_id=job.id
        )

    return render(
        request,
        'jobs/manage_applicants.html',
        {
            'job': job,
            'applications': applications,
            'status_choices': Application.STATUS_CHOICES,
        }
    )


@login_required
def edit_job(request, job_id):

    if request.user.role != 'recruiter':
        messages.error(request, 'Access denied.')
        return redirect('dashboard')

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=request.user
    )

    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)

        if form.is_valid():
            form.save()
            messages.success(request, 'Job updated successfully!')
            return redirect('dashboard')
    else:
        form = JobForm(instance=job)

    return render(
        request,
        'jobs/edit_job.html',
        {'form': form, 'job': job}
    )


@login_required
@require_POST
def delete_job(request, job_id):

    if request.user.role != 'recruiter':
        messages.error(request, 'Access denied.')
        return redirect('dashboard')

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=request.user
    )

    job.delete()

    messages.success(request, 'Job deleted successfully!')
    return redirect('dashboard')
