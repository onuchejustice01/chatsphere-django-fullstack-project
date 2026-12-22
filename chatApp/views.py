from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth.models import User, auth
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Conversation, Message
from django.views.decorators.cache import never_cache

# Create your views here.

def index(request):
  return render(request, 'index.html')

def register(request):
    if request.method == 'POST':
          username = request.POST['username']
          email = request.POST['email']
          password = request.POST['password']
          confirm_password = request.POST['confirm_password']

          if password == confirm_password:  
            if  User.objects.filter(username=username).exists():
                  messages.info(request,'email already in use')
                  return redirect('register')
            elif User.objects.filter(password = password).exists():
                messages.info(request,'password already in use')
                return redirect('register')
            else:
                User.objects.create_user(username=username, email=email, password=password)
                messages.success(request, 'Account created successfully. Please log in.')
                return redirect('login')
                
                return redirect('login')
          else:
              messages.info(request, 'password do not match')
              return redirect('register')
    else:
        return render(request, 'register.html')
        
@never_cache
def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = auth.authenticate(username = username, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('chat')
        else :
            messages.info(request, 'invalid credentials')
            return redirect('login')
    else:         
     return render(request, 'login.html')

@login_required
def chat(request):
    users = User.objects.exclude(id=request.user.id)

    return render(request, 'chat.html', {
        'users': users
    })



@login_required
def start_conversation(request, user_id):

    other_user = User.objects.get(id=user_id)

    conversation = Conversation.objects.filter(
        Q(participant_1=request.user, participant_2=other_user) |
        Q(participant_1=other_user, participant_2=request.user)
    ).first()

    if conversation is None:
        conversation = Conversation.objects.create(
            participant_1=request.user,
            participant_2=other_user
        )

    # Handle submitted messages
    if request.method == 'POST':
        content = request.POST.get('content')

        if content and content.strip():
            Message.objects.create(
                conversation=conversation,
                sender=request.user,
                content=content.strip()
            )

        return redirect('start_conversation', user_id=other_user.id)

    # Retrieve conversation messages
    messages = Message.objects.filter(
        conversation=conversation
    ).order_by('created_at')

    return render(request, 'chat.html', {
        'users': User.objects.exclude(id=request.user.id),
        'conversation': conversation,
        'other_user': other_user,
        'messages': messages
    })


def logout(request):
    auth.logout(request)
    return redirect('/')



@login_required
@require_POST
def clear_chat(request, conversation_id):
    conversation = get_object_or_404(
        Conversation,
        id=conversation_id
    )

    # Make sure the current user belongs to this conversation
    if request.user not in [
        conversation.participant_1,
        conversation.participant_2
    ]:
        return redirect('chat')

    # Identify the other participant
    other_user = (
        conversation.participant_2
        if conversation.participant_1 == request.user
        else conversation.participant_1
    )

    # Delete all messages, but keep the conversation
    conversation.messages.all().delete()

    return redirect('start_conversation', user_id=other_user.id)