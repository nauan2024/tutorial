#importa as ferramentas do django para criar as rotas e urls do Sistema
#path consegue puxar uma rota especifica 
#include consegue puxar rotas já definidas em outros arquivos ou até mesmo bibliotecas externas.

from django.urls import path, include

#importa os roteadores do rest_framework criam as rotas da api automaticamente
from rest_framework import routers

#imposta os atendentes as Views que conectam o usuário com os dados do banco de dados e os serializers que convertem os dados do banco de dados para json e vice-versa
from tutorial.quickstart import views

#cria um roteador automático padrão que cria rotas automaticamente para cada viewset que você criar, então não é necessário criar uma rota para cada viewset manualmente e crie as atividades do CRUD (Create, Read, Update, Delete) para cada viewset que você criar.
#cria uma tela com os endpoints 
router = routers.DefaultRouter()

#registra o endereço neste caso /Users/ e vincula a viewset UserViewSet que é responsável por lidar com as requisições para esse endpoint, então quando o usuário acessar /Users/ ele será direcionado para a viewset UserViewSet que irá lidar com a requisição e retornar os dados do banco de dados.
router.register(r"Users", views.UserViewSet)
router.register(r"Groups", views.GroupViewSet)


#lista oficial de urls do sistema reconhecidos pelo Django
urlpatterns = [
    #("")significa na raiz do site apurar mais depois, ele inclui todas as urls criada acima 
    path("", include(router.urls)),

#adiciona as telas prontas de login e logout para você conseguir entrar na API
    path("api-auth/", include("rest_framework.urls", namespace="rest_framework"))
]