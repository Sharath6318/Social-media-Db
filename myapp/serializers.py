from rest_framework import serializers

from myapp.models import User, Post

class Userserializer(serializers.ModelSerializer):

    class Meta:

        model = User
        
        fields = ["id", "username", "email", "phone", "password"]

        read_only_fields = ['id']

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
    
class PostSerializer(serializers.ModelSerializer):

    class Meta:

        model = Post

        fields = "__all__"

        read_only_fields = ["id", "created_at", "user_object"]

