from rest_framework import serializers
from accounts.models import User,EmployerProfile

class EmployerSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:

        model = User

        fields = ['id', 'username', 'password', 'email', 'phone', 'role']

        read_only_fields = ['id', 'role']

    def create(self, validated_data):

        return User.objects.create_user(**validated_data,role="employer")

class EmployerProfileSerializer(serializers.ModelSerializer):

    class Meta:

        model = EmployerProfile

        fields = '__all__'

        read_only_fields = ['id', 'user', 'created_at', 'updated_at']