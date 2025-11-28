from django.shortcuts import render
from .serializers import SignSerializers
from  rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from .models import Sign


class SignList(ListCreateAPIView):
    queryset = Sign.objects.all()
    serializer_class = SignSerializers

class SignDetail(RetrieveUpdateDestroyAPIView):
    queryset = Sign.objects.all()
    serializer_class = SignSerializers