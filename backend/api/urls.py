from django.urls import path
from api import views


urlpatterns = [
    path('customer/', views.customerList.as_view()),
]