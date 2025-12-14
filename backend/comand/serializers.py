from rest_framework import serializers
from .models import FotbollComand,CoachComand,Coach,ManageComand,Manage,Playr_fotboll

class FotbollComandSerializer(serializers.ModelSerializer):
    class Meta:
        model = FotbollComand
        field = '__all__' 


class CoachComandSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoachComand
        field = '__all__'


class CoachSerializer(serializers.ModelSerializer):
    class Meta:
        model = Coach
        field = "__all__"

class ManageComandSerializer(serializers.ModelSerializer):
    class Meta:
        model = ManageComand
        field = "__all__"

class ManageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Manage
        field = '__all__'

class Playr_fotboll(serializers.ModelSerializer):
    class Meta:
        model = Playr_fotboll
        field = '__all__'      