from rest_framework import serializers

from myapp.models import User, Post, Like, Comment

class Userserializer(serializers.ModelSerializer):

    class Meta:

        model = User
        
        fields = ["id", "username", "email", "phone", "password"]

        read_only_fields = ['id']

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
    
class PostSerializer(serializers.ModelSerializer):

    user_object = serializers.StringRelatedField(read_only = True)

    likes = serializers.SerializerMethodField(read_only = True)

    comments = serializers.SerializerMethodField(read_only = True)

    class Meta:

        model = Post

        fields = "__all__"

        read_only_fields = ["id", "created_at", "user_object"]

    
    def get_likes(self, object):

        like_obj = Like.objects.filter(post_object = object)

        serializer_inst = LikeSerializer(like_obj, many = True)

        return serializer_inst.data
    
    def get_comments(self, object):

        comment_obj = Comment.objects.filter(post_object = object)

        serializers_inst = CommentSerailzer(comment_obj, many = True)

        return serializers_inst.data


class LikeSerializer(serializers.ModelSerializer):

    class Meta:

        model = Like

        fields = "__all__"

        read_only_fields = ['id', 'user_object', 'post_object', 'created_at']


class CommentSerailzer(serializers.ModelSerializer):

    class Meta:

        model = Comment

        fields = "__all__"

        read_only_fields = ['id', 'user_object', "post_object", "created_at"]



