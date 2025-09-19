from django.db import models

class Message(models.Model):
    """Message model"""

    text = models.TextField()

    def __str__(self):
        """String method"""
        return str(self.text)[:50]  # Return first 50 characters
                                    # for message title. 