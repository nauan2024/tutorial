from django.contrib.auth.models import User, Group
from rest_framework import serializers

class UserSerializer(serializers.HyperlinkedModelSerializer):
    #conversão dados para json HyperlinkedModelSerializer
    class Meta:
        #meta diz qual tabela de banco de dados será usada para essa classe e os fields servem para dizer os campos e suas ordens 
        model = User
        fields = ['url', 'username', 'email', 'groups', 'password']

class GroupSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Group
        fields = ['url', 'name']
