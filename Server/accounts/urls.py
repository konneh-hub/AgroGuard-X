from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    AuthHealthCheckView,
    RegisterView,
    LoginView,
    LogoutView,
    TokenRefreshViewCustom,
    ForgotPasswordView,
    ResetPasswordView,
    ChangePasswordView,
    ProfileView,
)

urlpatterns = [
    path('', AuthHealthCheckView.as_view(), name='auth-health-check'),
    path('register/', RegisterView.as_view(), name='auth-register'),
    path('login/', LoginView.as_view(), name='token_obtain_pair'),
    path('logout/', LogoutView.as_view(), name='auth-logout'),
    path('token/refresh/', TokenRefreshViewCustom.as_view(), name='token_refresh'),
    path('forgot-password/', ForgotPasswordView.as_view(), name='auth-forgot-password'),
    path('reset-password/', ResetPasswordView.as_view(), name='auth-reset-password'),
    path('change-password/', ChangePasswordView.as_view(), name='auth-change-password'),
    path('profile/', ProfileView.as_view(), name='auth-profile'),
]
