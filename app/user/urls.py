"""
URL mappings for the user API.
"""
from django.urls import path

from user import views


APP_NAME = 'user'

urlpatterns = [
    path('create/', views.CreateUserView.as_view(), name='create'),
    path('token/', views.CreateTokenView.as_view(), name='create-token'),
    path('me/', views.ManageUserView.as_view(), name='manage'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
]
