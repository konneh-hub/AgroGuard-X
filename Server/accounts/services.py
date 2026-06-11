from django.contrib.auth import get_user_model

User = get_user_model()


class UserService:
    @staticmethod
    def get_user_by_email(email):
        return User.objects.filter(email=email).first()

    @staticmethod
    def create_user(**data):
        return User.objects.create_user(**data)


from django.core.mail import send_mail
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.conf import settings


class PasswordService:
    @staticmethod
    def send_password_reset_email(user):
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)
        # In a real deployment, build an absolute URL from frontend settings
        reset_link = f"/api/auth/reset-password/?uid={uid}&token={token}"
        subject = 'AgroGuard X password reset'
        message = f"Hello {user.full_name},\n\nUse the following link to reset your password:\n{reset_link}\n\nIf you didn't request this, ignore this message."
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [user.email])
        return reset_link
