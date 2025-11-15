from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='expenses-home'),
    path('expense/<int:pk>/', views.expense_detail, name='expense-detail'),
    path('expense/add/', views.expense_add, name='expense-add'),
    path('expense/<int:pk>/edit/', views.expense_edit, name='expense-edit'),
    path('expense/<int:pk>/delete/', views.expense_delete, name='expense-delete'),
    path('summary/', views.summary, name='expenses-summary'),
]

