from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from catalog import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Авторизация
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),

    # Основные страницы
    path('', views.movie_list, name='home'),
    path('category/<int:category_id>/', views.movie_list, name='category'),
    path('search/', views.movie_list, name='search'),
]