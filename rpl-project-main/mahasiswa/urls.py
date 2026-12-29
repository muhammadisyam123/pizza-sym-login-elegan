from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('pesan/', views.buat_pesanan, name='buat_pesanan'),
    path('bayar/<uuid:kode>/', views.pembayaran, name='pembayaran'),
    path('penjual/login/', auth_views.LoginView.as_view(
        template_name='mahasiswa/seller_login.html',
        redirect_authenticated_user=True,
    ), name='seller_login'),
    path('penjual/logout/', auth_views.LogoutView.as_view(), name='seller_logout'),
    path('penjual/dashboard/', views.seller_dashboard, name='seller_dashboard'),
]
