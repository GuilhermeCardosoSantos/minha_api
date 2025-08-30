# users/backends.py
from django.contrib.auth.backends import BaseBackend
from users.models import User

class EmailBackend(BaseBackend):
    """
    Permite autenticar usuários da tabela `User` usando email + senha.
    """
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            
            user = User.objects.get(email=username)
            if user.check_password(password):
                request.session.flush()
                return user
        except User.DoesNotExist:
            return None

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None
