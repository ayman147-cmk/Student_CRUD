from django.contrib import admin
from django.urls import path
from app_etudiant import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('retrive/', views.retrive_all_etd, name='retrive'),
    path('create_etd/', views.creat, name='creat'),
    path('delete/<int:etd_id>/', views.delete_etd, name='delete'),
    path('update/<int:etd_id>/', views.update_emp, name='update'),
]