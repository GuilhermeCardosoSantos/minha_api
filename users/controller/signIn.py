from django.contrib.auth import authenticate, login, logout
from django.views.decorators.csrf import ensure_csrf_cookie
from rest_framework.response import Response
from rest_framework import status

from users.models import User

@ensure_csrf_cookie  # garante envio do csrftoken
def signIn(request):
    user = User.objects.get(email='guilherme@example.com')
    print(user.check_password('123456'))  
    email = request.data.get('email')
    password = request.data.get('password')
    print(email, password)
    user = authenticate(request, username=email, password=password)
    if user is not None:
        login(request, user)  # cria cookie sessionid
        return Response({"msg": "Login bem-sucedido"}, status=status.HTTP_200_OK)
    else:
        return Response({"msg": "Credenciais inválidas"}, status=status.HTTP_401_UNAUTHORIZED)
