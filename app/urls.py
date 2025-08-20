from django.urls import path
from app import views


urlpatterns = [
    path('hello/', views.hello,name='hello'),
    path('', views.job_list, name='jobs_home'),
    path('job/search', views.job_details_search, name='job_details_search'),
    path('job/<int:job_id>', views.job_details, name='job_details'),
] 