from django.shortcuts import render

# Create your views here.
from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveUpdateDestroyAPIView
from accounts.serializers import EmployerSerializer

class EmployerCreateView(CreateAPIView):

    serializer_class = EmployerSerializer
