from django.urls import path
from . import views

urlpatterns = [
  path('', views.index, name='index'),
  path('register/', views.register, name='register'),
  path('login/', views.login, name='login'),
  path('chat/', views.chat, name='chat'),
  path('logout/', views.logout, name='logout'),
  path('chat/<int:user_id>/', views.start_conversation, name='start_conversation'),
  path('chat/clear/<int:conversation_id>/', views.clear_chat, name='clear_chat'),
]