from django.urls import path
from . import views


urlpatterns = [
    # Assignments CRUD
    path('', views.assignments_list, name='assignments_list'),
    path('add/', views.add_assignment, name='add_assignment'),
    path('<int:pk>/edit/', views.edit_assignment, name='edit_assignment'),
    path('<int:pk>/delete/', views.delete_assignment, name='delete_assignment'),
    path('calendar/', views.calendar_view, name='calendar'),
]
