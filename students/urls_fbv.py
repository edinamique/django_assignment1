from django.urls import path
from . import views_fbv as views

app_name = 'fbv'

urlpatterns = [
    path('', views.student_list, name='list'),
    path('create/', views.student_create, name='create'),
    path('<int:pk>/update/', views.student_update, name='update'),
    path('<int:pk>/delete/', views.student_delete, name='delete'),
]
