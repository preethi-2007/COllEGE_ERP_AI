from django.db import models
from django.contrib.auth.models import User

SESSION_TYPE_CHOICES = [
    ('general','General Query'),('exam_help','Exam Preparation'),
    ('fee_query','Fee Query'),('attendance','Attendance Query'),
    ('placement','Placement Guidance'),('timetable','Timetable Query'),
]

class ChatSession(models.Model):
    user         = models.ForeignKey(User, on_delete=models.CASCADE, related_name='chat_sessions')
    title        = models.CharField(max_length=200, blank=True)
    session_type = models.CharField(max_length=20, choices=SESSION_TYPE_CHOICES, default='general')
    created_at   = models.DateTimeField(auto_now_add=True)
    updated_at   = models.DateTimeField(auto_now=True)
    is_active    = models.BooleanField(default=True)

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        return f"{self.user.username} | {self.title or 'Session'} | {self.created_at.date()}"

    def get_context_messages(self, limit=20):
        messages = self.messages.order_by('-created_at')[:limit]
        return [{"role": m.role, "content": m.content} for m in reversed(list(messages))]


class ChatMessage(models.Model):
    ROLE_CHOICES = [('user','User'),('assistant','Assistant'),('system','System')]

    session    = models.ForeignKey(ChatSession, on_delete=models.CASCADE, related_name='messages')
    role       = models.CharField(max_length=10, choices=ROLE_CHOICES)
    content    = models.TextField()
    tokens_used= models.PositiveIntegerField(default=0)
    model_used = models.CharField(max_length=50, default='claude-sonnet-4-20250514')
    created_at = models.DateTimeField(auto_now_add=True)
    is_error   = models.BooleanField(default=False)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        preview = self.content[:60] + '...' if len(self.content) > 60 else self.content
        return f"[{self.role}] {preview}"


class AIFeedback(models.Model):
    message    = models.OneToOneField(ChatMessage, on_delete=models.CASCADE, related_name='feedback', limit_choices_to={'role':'assistant'})
    is_helpful = models.BooleanField()
    comment    = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{'👍' if self.is_helpful else '👎'} on message {self.message_id}"
