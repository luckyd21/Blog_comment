from rest_framework import serializers
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from .models import Blog,Comment,Like
from .serializers import BlogSerializer,CommentSerializer
class BlogViewSet(ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    permission_classes = [IsAuthenticated]
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
class LikeToggleView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        blog_id = request.data.get('blog')
        user = request.user
        like = Like.objects.filter(user=user,blog_id=blog_id).first
        if like:
            like.delete()
            return Response({"message":"Unliked"})
        else:
            Like.objects.create(user=user,blog_id=blog_id)
            return Response({"message":"liked"})
