from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('jobs/', views.job_list, name='job_list'),
    path('jobs/post/', views.post_job, name='post_job'),
    path('jobs/<int:job_id>/', views.job_detail, name='job_detail'),
    path('jobs/<int:job_id>/apply/', views.apply_job, name='apply_job'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path('jobs/<int:job_id>/applicants/',views.manage_applicants,name='manage_applicants'),
    path('jobs/<int:job_id>/edit/',views.edit_job,name='edit_job'),
    path('jobs/<int:job_id>/delete/',views.delete_job,name='delete_job'),

]