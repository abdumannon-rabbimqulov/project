from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.db.models import Q
from .models import Conversation, Message
from .forms import MessageForm

User = get_user_model()

@login_required
def conversations(request):
    """
    List all conversations for the current user
    """
    user_conversations = Conversation.objects.filter(
        Q(participant1=request.user) | Q(participant2=request.user)
    ).order_by('-updated_at')
    
    context = {
        'conversations': user_conversations,
    }
    return render(request, 'messaging/conversations.html', context)


@login_required
def conversation_detail(request, conversation_id):
    """
    View a specific conversation
    """
    conversation = get_object_or_404(Conversation, id=conversation_id)
    
    if request.user not in [conversation.participant1, conversation.participant2]:
        messages.error(request, 'You do not have permission to view this conversation.')
        return redirect('messaging:conversations')
    
    messages_list = conversation.messages.all()
    
    # Mark messages as read
    unread_messages = messages_list.filter(is_read=False).exclude(sender=request.user)
    for msg in unread_messages:
        msg.is_read = True
        msg.save()
    
    if request.method == 'POST':
        form = MessageForm(request.POST, request.FILES)
        if form.is_valid():
            message = form.save(commit=False)
            message.conversation = conversation
            message.sender = request.user
            message.save()
            return redirect('messaging:conversation_detail', conversation_id=conversation.id)
    else:
        form = MessageForm()
    
    context = {
        'conversation': conversation,
        'messages': messages_list,
        'form': form,
        'other_participant': conversation.get_other_participant(request.user),
    }
    return render(request, 'messaging/conversation_detail.html', context)


@login_required
def start_conversation(request, username):
    """
    Start a new conversation with a user
    """
    other_user = get_object_or_404(User, username=username)
    
    if request.user == other_user:
        messages.error(request, 'You cannot start a conversation with yourself.')
        return redirect('home')
    
    # Check if conversation already exists
    conversation = Conversation.objects.filter(
        Q(participant1=request.user, participant2=other_user) |
        Q(participant1=other_user, participant2=request.user)
    ).first()
    
    if not conversation:
        conversation = Conversation.objects.create(
            participant1=request.user,
            participant2=other_user
        )
    
    return redirect('messaging:conversation_detail', conversation_id=conversation.id)
