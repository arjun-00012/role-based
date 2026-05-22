from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register, name='register'),  # Added trailing slash
    path('login/', views.login_view, name='login_view'),
    path('home/', views.home, name='home'),
    path('admin/', views.admin, name='admin'),  # Example for admin role
    path('employee/', views.employee, name='employee'),
    path('customer/', views.customer, name='customer'),
]

