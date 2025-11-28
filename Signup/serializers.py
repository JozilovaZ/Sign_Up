from rest_framework import serializers
from .models import Sign

class SignSerializers(serializers.ModelSerializer):
    class Meta:
        model=Sign
        fields = '__all__'
