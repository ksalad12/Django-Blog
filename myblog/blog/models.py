from django.db import models

class Blog(models.Model):
    title = models.CharField(max_length=200)
    image = models.URLField(max_length=2025)  # use URLField or ImageField if uploading
    content = models.TextField()
    description = models.CharField(max_length=300)
    date = models.DateTimeField(auto_now_add=True)
    likes = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title


class Comment(models.Model):
    post = models.ForeignKey(Blog, related_name='comments', on_delete=models.CASCADE)  
    name = models.CharField(max_length=300)
    email = models.EmailField()
    body = models.TextField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.name} on {self.post}"
