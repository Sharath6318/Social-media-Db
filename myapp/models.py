from django.db import models

from django.contrib.auth.models import AbstractUser

### custom authentication
class User(AbstractUser):

    phone = models.CharField(max_length=15)

class Post(models.Model):

    title = models.CharField(max_length=100)

    image = models.ImageField(upload_to="post_images", null=True, blank=True)

    content = models.TextField(blank=True)

    caption = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    STATUS_CHOICE = (
        ("public", 'Public'),
        ("private", 'Private'),
        ("friends_only", 'Friends Only')
    )

    status = models.CharField(max_length=200, choices=STATUS_CHOICE, default='public')

    user_object = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")

    def __str__(self):
        return self.title
    
class Like(models.Model):

    user_object = models.ForeignKey(User, on_delete=models.CASCADE, related_name="likes")

    post_object = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="likes")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:

        unique_together = ["post_object", "user_object"]


class Comment(models.Model):

    user_object = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')

    post_object = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.message




    


    




