from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models

# -------------------------
# Classe de usuário customizada
# -------------------------
# Herdamos de AbstractBaseUser para criar nosso próprio modelo de usuário
# Herdamos de PermissionsMixin para ter suporte a permissões e superusuário
class User(AbstractBaseUser, PermissionsMixin):

    # -------------------------
    # Campos do usuário
    # -------------------------
    
    id = models.BigAutoField(primary_key=True)
    
    # Email será usado como identificador principal (login)
    # unique=True -> não pode ter dois usuários com o mesmo email
    # primary_key=True -> email será a chave primária da tabela (substitui id)
    email = models.EmailField(unique=True)

    # Indica se o usuário está ativo ou desativado
    # Campos do Django usam isso para permitir login
    is_active = models.BooleanField(default=True)

    # Indica se o usuário tem acesso ao admin
    # False por padrão
    is_staff = models.BooleanField(default=False)

    # -------------------------
    # Configuração de login
    # -------------------------

    # Campo usado para autenticação/login
    # Aqui definimos que o login será pelo email
    USERNAME_FIELD = 'email'

    # Campos obrigatórios quando criamos um superusuário
    # Vazio porque apenas email é obrigatório
    REQUIRED_FIELDS = []

    # -------------------------
    # Grupos e permissões
    # -------------------------
    
    # Relacionamento muitos-para-muitos com grupos do Django
    # blank=True -> pode estar vazio
    # related_name='customuser_set' -> evita conflito com o padrão auth.User
    groups = models.ManyToManyField(
        'auth.Group',
        blank=True,
        related_name='customuser_set'
    )

    # Relacionamento muitos-para-muitos com permissões individuais
    # blank=True -> pode estar vazio
    # related_name='customuser_set' -> evita conflito
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        blank=True,
        related_name='customuser_set'
    )

    # -------------------------
    # Métodos da classe
    # -------------------------
    
    # Retorna uma representação legível do objeto
    # Ex.: quando aparece no admin ou shell, mostrará o email
    def __str__(self):
        return self.email
