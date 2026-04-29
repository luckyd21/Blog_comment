from rest_framework import serializers

from .models import Blog,Comment,Like
class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = "__all__"
        read_only_fields =['user']
class BlogSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True,read_only=True)
    class Meta:
        model = Blog
        fields = "__all__"
        read_only_fields = ['user']
class BlogLikeSerializer(serializers.ModelSerializer):
    total_likes = serializers.SerializerMethodField()
    class Meta:
        model = Like
        fields = "__all__"
        def get_total_likes(self,obj):
            return obj.likes.count()

