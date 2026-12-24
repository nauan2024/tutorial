#Views conectam os dados do banco de dados com a requisição do usuário eles sempre tem um input e retornam um output entendi certo?


from djano.contrib.auth.models import Group, User
#importa as fichas do banco de dados
from rest_framework import viewsets, permissions
#controla as permissões de acesso a api

from tutorial.quickstart.serializers import GroupSerializer, UserSerializer
#importa os serializers que são responsáveis por converter os dados do banco de dados para json e vice-versa

#viewsets são basicamente caixas com toda a configuração do CRUD (Create, Read, Update, Delete) para um modelo específico. Entender melhor depoisd
class UserViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows users to be viewed or edited.
    """
    #querySet define quais os dados do banco de dados que serão utilizados, o user.objects.all puxa todos os dados e o -datejoined ordena os dados do mais recente para o mais antigo
    queryset = User.objects.all().order_by('-date_joined')
    #define qual serializer/tradutor será utilizado 
    serializer_class = UserSerializer
    #esse define que apenas usuários autenticados podem acessar essa view, embora eu não tenha entendido até então como funciona a autenticação, mas pelo que entendi é necessário estar logado para acessar essa view
    permission_classes = [permissions.IsAuthenticated] 

class GroupViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows groups to be viewed or edited.
    """
    queryset = Group.objects.all().order_by('-date_joined')
    serializer_class = GroupSerializer
    permission_classes = [permissions.IsAuthenticated]
