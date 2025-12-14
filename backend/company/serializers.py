from rest_framework import serializers 
from .models import Company  

class Companyserialiser(serializers.modelSerializers):
    class Meta:
        model = Company
        field = '__all__'



