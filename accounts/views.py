from django.shortcuts import render

# Create your views here.
from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveUpdateDestroyAPIView
from accounts.serializers import EmployerSerializer

from rest_framework import authentication,permissions
from accounts.permissions import IsEmployer
from accounts.models import User

from accounts.models import EmployerProfile
from accounts.serializers import EmployerProfileSerializer

class EmployerCreateView(CreateAPIView):

    serializer_class = EmployerSerializer


class EmployerProfileRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    serializer_class = EmployerProfileSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsEmployer]

    def get_queryset(self):
        return EmployerProfile.objects.filter(user=self.request.user)

    