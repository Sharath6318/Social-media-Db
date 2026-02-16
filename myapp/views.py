from django.shortcuts import render

from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveAPIView, DestroyAPIView
from rest_framework import authentication, permissions


from myapp.serializers import Userserializer, PostSerializer
from myapp.models import Post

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
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Post.objects.filter(user_object = self.request.user)








    

    


        


