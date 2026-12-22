from django.db import models
from django.contrib.auth.models import User
from datetime import datetime
# Create your models here.

class Conversation(models.Model):
  participant_1 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='conversation_as_participant_1')
  participant_2 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='conversations_as_participant_2')
  created_at = models.DateTimeField(auto_now_add=True)


class Message(models.Model):
    conversation = models.ForeignKey(
        Conversation,
        on_delete=models.CASCADE,
        related_name='messages'
    )

    sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='sent_messages'
    )

    content = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)