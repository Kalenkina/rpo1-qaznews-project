from django.db import models

class Category(models.Model):
    name = models.CharField("Category name", max_length=100)

    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField("Post title", max_length=250)
    image = models.CharField("image URL link", max_length=500)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Category")
    description = models.TextField("Description")
    created_at = models.DateTimeField("Created at", auto_now_add=True)

    def __str__(self):
        return self.title

class Adv(models.Model):
    name = models.CharField("Advertisement title", max_length=255, default="Adv name")
    image = models.CharField("Image URL link", max_length=500)

    def __str__(self):
        return self.name