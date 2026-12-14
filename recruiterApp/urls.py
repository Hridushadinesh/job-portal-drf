from django.urls import path
from . import views


urlpatterns=[
    
    path('jobcreatelist/',views.JobCreateListView.as_view()),
    path('jobmodify/<int:id>/',views.JobRetrieveUpdateDeleteView.as_view())
]