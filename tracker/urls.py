from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add/', views.add_entry, name='add_entry'),
    path('entry/<int:pk>/', views.entry_detail, name='entry_detail'),
    path('entry/<int:pk>/delete/', views.delete_entry, name='delete_entry'),
    path('profile/', views.profile, name='profile'),
    path('history/', views.history, name='history'),
    path('api/chart-data/', views.chart_data_api, name='chart_data_api'),
]
