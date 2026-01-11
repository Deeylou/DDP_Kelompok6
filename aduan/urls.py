from django.urls import path
from . import views
from .views import about_view, gallery_view
from .views import home_view

urlpatterns = [
    path('', home_view, name='home'),  # root = home
    path('aduan_list/', views.aduan_list, name='aduan_list'),
    path('buat/', views.aduan_create, name='aduan_create'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('admin/aduan/', views.admin_aduan_list, name='admin_aduan_list'),
    path('admin/aduan/<int:aduan_id>/', views.admin_aduan_detail, name='admin_aduan_detail'),
    path('register/', views.register_view, name='register'),
    path('about/', about_view, name='about'),
    path('gallery/', gallery_view, name='gallery'),
]
