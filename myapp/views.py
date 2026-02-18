from django.shortcuts import render

from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveAPIView, DestroyAPIView
from rest_framework import authentication, permissions


from myapp.serializers import Userserializer, PostSerializer, LikeSerializer, CommentSerailzer
from myapp.models import Post
from myapp.permissions import IsOwner

class RegisterView(CreateAPIView):

    serializer_class = Userserializer


class PostCreateListView(CreateAPIView, ListAPIView):

    serializer_class = PostSerializer

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):

        serializer.save(user_object = self.request.user)

    def get_queryset(self):
        return Post.objects.filter(user_object = self.request.user)


class PostRetriveView(RetrieveAPIView):

    serializer_class = PostSerializer

    queryset = Post.objects.all()

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]


class PostDestrolyView(DestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsOwner]

    queryset = Post.objects.all()

class LikeCreateView(CreateAPIView):

    serializer_class = LikeSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        
        id = self.kwargs.get('pk')

        post_instance = Post.objects.get(id = id)

        serializer.save(post_object = post_instance, user_object = self.request.user)


class CommentCreateView(CreateAPIView):

    serializer_class = CommentSerailzer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]


    def perform_create(self, serializer):
        
        id = self.kwargs.get('pk')

        post_inst = Post.objects.get(id = id)

        serializer.save(post_object = post_inst, user_object = self.request.user)
    






    










    

    


        


