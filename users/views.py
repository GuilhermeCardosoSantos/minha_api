from rest_framework import viewsets, status
from rest_framework.decorators import action, authentication_classes, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.views.decorators.csrf import csrf_exempt
from .models import User
from .serializers import UserSerializer

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def create(self, request, *args, **kwargs):
        """
        Cria um novo usuário sem exigir CSRF nem autenticação.
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()  # Salva usando o serializer
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['get'])
    def register(self, request, pk=None):
        """
        Endpoint GET /v1/users/<pk>/register/
        """
        return Response({"msg": f"Perfil do usuário {pk}"}, status=status.HTTP_200_OK)

    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def signIn(self, request):
        """
        Endpoint POST /v1/users/signIn/
        """
        from users.controller.signIn import signIn
        return signIn(request)


class PublicUserCreateViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['post'])
    def signIn(self, request):
        """
        Endpoint POST /v1/users/signIn/
        """
        from users.controller.signIn import signIn
        return signIn(request)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Cria o usuário sem salvar ainda
        user = User(
            email=serializer.validated_data['email'],
        )
        
        # Define a senha corretamente usando set_password
        user.set_password(serializer.validated_data['password'])
        user.save()  # salva no banco com a senha em hash

        # Retorna os dados do serializer (sem expor a senha)
        return Response(serializer.data, status=status.HTTP_201_CREATED)