from django.urls import path
from .views import create_employee, update_employee, list_employee, del_employee



urlpatterns = [
    path('', list_employee, name="list"),
    path('create/', create_employee, name="create"),
    path('update/<int:pk>/', update_employee, name="update"),
    path('delete/<int:pk>/', del_employee, name="delete_employee")
    ]