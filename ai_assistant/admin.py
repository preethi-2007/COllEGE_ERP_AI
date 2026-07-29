from django.contrib import admin
from .models import ChatSession, ChatMessage, AIFeedback

@admin.register(ChatSession)
class ChatSessionAdmin(admin.ModelAdmin):
    list_display  = ['user','title','session_type','created_at','is_active']
    list_filter   = ['session_type','is_active']
    search_fields = ['user__username','title']

@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ['session','role','tokens_used','created_at','is_error']
    list_filter  = ['role','is_error']

@admin.register(AIFeedback)
class AIFeedbackAdmin(admin.ModelAdmin):
    list_display = ['message','is_helpful','created_at']
    list_filter  = ['is_helpful']
