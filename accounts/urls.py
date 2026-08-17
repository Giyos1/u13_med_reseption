from django.urls import path
from .views import ProfileView, RegisterView, PasswordResetView

urlpatterns = [
    path("profile/", ProfileView.as_view(), name="profile"),
    path("register/", RegisterView.as_view(), name="register"),
    path("password-reset/", PasswordResetView.as_view()),

]
