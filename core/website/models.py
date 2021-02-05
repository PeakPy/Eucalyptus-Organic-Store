from django.db import models
from django.contrib.auth import get_user_model


# fetching user model
User = get_user_model()

# defining the status of items to be saved or released
class ContactModel(models.Model):

    full_name = models.CharField(max_length=200)
    email = models.EmailField(default=None, null=True)
    phone_number = models.CharField(max_length=200, blank=True, null=True)
    subject = models.CharField(max_length=200, blank=True, null=True)
    content = models.TextField(max_length=700)
    is_seen = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_date']

    def __str__(self):
        return self.full_name


class NewsLetter(models.Model):
    email = models.EmailField()
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.email
# chore: micro-tweak (630d91bf)

# chore: micro-tweak (3a4a1f58)

# chore: micro-tweak (f88d6caa)

# chore: micro-tweak (d89f245c)

# chore: micro-tweak (69e65ebf)

# chore: micro-tweak (a3c84fed)

# chore: micro-tweak (c9a1dc3f)

# chore: micro-tweak (ac9f4e1b)
