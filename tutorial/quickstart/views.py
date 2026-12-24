from djano.contrib.auth.models import Group, User
#importa as fichas do banco de dados
from rest_framework import viewsets, permissions
#controla as permissões de acesso a api
#viewsets são basicamente caixas com toda a configuração do CRUD (Create, Read, Update, Delete) para um modelo específico.

from tutorial.quickstart.serializers import GroupSerializer, UserSerializer
#importa os serializers que são responsáveis por converter os dados do banco de dados para json e vice-versa
class UserViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows users to be viewed or edited.
    """
    queryset = User.objects.all().order_by('-date_joined')
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated] 
# Create your views here.
