from django.urls import path

from user import views

app_name = "user"

urlpatterns = [
    path("registration/", views.RegisterPageView.as_view(), name="registration"),
    path("login/", views.LoginPageView.as_view(), name="login"),
    path("profile/", views.UserProfileView.as_view(), name="profile"),
    path("avatar/", views.ProfileUpdateView.as_view(), name="avatar_update"),
    path("logout/", views.LogoutPageView.as_view(), name="logout"),
    path("user/", views.UserProfileView.as_view(), name="user_profile"),
]
