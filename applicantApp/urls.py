from django.urls import path
from . import views

urlpatterns=[
    path('joblistview',views.JobListView.as_view()),
    path('jobdetailview/<int:id>/', views.JobDetailView.as_view()),
    path('apply/',views.ApplyJobView.as_view()),
    path('appliedjobs/',views.AppliedJobListView.as_view()),
    path('filterjob/',views.JobFilterView.as_view())

]