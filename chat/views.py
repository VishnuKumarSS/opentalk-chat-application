import pdb
import traceback
from django.shortcuts import get_object_or_404, render, redirect
from chat.models import ImageUpload, Messages, Room
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from datetime import timedelta
from django.db.models import F, OuterRef, Q, Subquery
from .forms import ImageForm
from .mongo_models import *
import base64


def rooms_for(user):
    """
    Rooms for the lists on the home page and beside a chat. Signed-in users also get
    each room's last message, and the rooms with the newest messages come first.
    """
    rooms = Room.objects.all()
    if not user.is_authenticated:
        return rooms
    latest = Messages.objects.filter(room=OuterRef('pk'))
    return rooms.annotate(
        last_message=Subquery(latest.values('message')[:1]),
        last_user=Subquery(latest.values('user__username')[:1]),
        last_at=Subquery(latest.values('created_on')[:1]),
    ).order_by(F('last_at').desc(nulls_last=True), 'id')


def group_messages(messages):
    """Puts messages one person sent within ten minutes together. Newest first."""
    groups = []
    for message in messages:
        last = groups[-1] if groups else None
        if last and last['user'] == message.user and last['oldest'] - message.created_on < timedelta(minutes=10):
            last['messages'].append(message)
            last['oldest'] = message.created_on
        else:
            groups.append({
                'user': message.user,
                'colour': (0, 1, 3)[message.user.id % 3],  # not mint, that is your own messages
                'messages': [message],
                'newest': message.created_on,
                'oldest': message.created_on,
            })
    return groups


def room_name_problem(name):
    """Why a room can't have this name, or None. The name has to fit in the database and in one part of an address."""
    if not name:
        return 'Type a name for the room.'
    if '/' in name:
        return "A room name can't have a slash (/) in it."
    if name in ('.', '..'):
        return f'A room can\'t be called "{name}".'
    if '\0' in name:
        return "That name has a character that rooms can't use."
    if len(name) > 250:
        return 'A room name can have up to 250 characters.'


def refuse_room(request, name, problem, status=200):
    """The home page with the refused name still in its field and the reason under it."""
    context = {'rooms_list': rooms_for(request.user), 'typed_name': name, 'problem': problem}
    return render(request, 'home.html', context, status=status)


def home(request):
    """
    Function used for showing landing page of the application.
    
    :param request: HTTP Request
    :return: HTTP Response
    """
    context = {}
    rooms_list = []
    try:
        if request.method == 'POST':
            custom_roomname = request.POST['input_roomname'].strip()
            problem = room_name_problem(custom_roomname)
            if problem:
                return refuse_room(request, custom_roomname, problem)
            return redirect('chat:room', custom_roomname)
        else:
            rooms_list = rooms_for(request.user)
            context['rooms_list'] = rooms_list        
    except Exception as error:
        print(error)
    return render(request, 'home.html', context)


def room(request, room_name):
    """
    Function that handles all the Chat messages for authorized users.
    
    :param request: HTTP Request
    :return: HTTP Response
    """
    context = {}
    messages = []

    problem = room_name_problem(room_name)
    if problem:
        return refuse_room(request, room_name, problem, status=400)

    room = Room.objects.filter(name=room_name).first()
    if request.user.is_authenticated:
        if room:
            # messages = Messages.objects.filter(user=request.user, room=room)
            messages = Messages.objects.filter(room=room).select_related('user', 'image')
        else:
            room = Room(name=room_name)
            room.save()

    context['room_name'] = room_name
    context['groups'] = group_messages(messages)
    context['rooms_list'] = rooms_for(request.user)

    return render(request, 'chatroom.html', context)


def image_upload_view(request, room_name):
    """Process images uploaded by signed-in users. The page asks everyone else to sign in."""
    if request.method == 'POST' and request.user.is_authenticated:
        room_obj = get_object_or_404(Room, name=room_name)
        form = ImageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            # Get the current instance object to display in the template
            img_obj = form.instance  # it will return the image model object
            # return render(request, 'image_upload.html', {'form': form, 'img_obj': img_obj})
            Messages.objects.create(user=request.user, message=img_obj.title, room=room_obj, image=img_obj)
            return redirect('chat:room', room_name)
    else:
        form = ImageForm()
    return render(request, 'image_upload.html', {'form': form})


def signup_view(request):
    """
    Function that handles all the registration or signup part.
    
    :param request: HTTP Request
    :return: HTTP Response
    """
    context = {}

    if request.user.is_authenticated: # if the user is already authenticated
        return redirect('/')

    if request.method == 'POST':  # if user filled the form
        form = UserCreationForm(request.POST)  # passing the data's for further use

        if form.is_valid():  # this is the function of above django's UserCreatingForm
            form.save()  # saving form for further use
            username = request.POST['username']  # entered_username
            password = request.POST['password1']  # entered_password
            user = authenticate(request, username=username, password=password)

            if user:
                login(request, user)
                return redirect('/')

        else:
            print('Form is not valid!')
            return render(request, 'signup.html', {'form': form})
            
    else:
        print('First time opened')
        return render(request, 'signup.html', context)


def signin_view(request):
    """
    Function that handles signing up the users.
    
    :param request: HTTP Request
    :return: HTTP Response
    """
    context = {}
    if request.user.is_authenticated:
        return redirect('/')
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('/')
        else:
            return render(request, 'signin.html', context)
    else:
        return render(request, 'signin.html', context)


def signout_view(request):
    """
    Function that handles signing out the users.
    
    :param request: HTTP Request
    :return: HTTP Response
    """
    logout(request)
    return redirect('/')


# def room(request, room_name):
#     context = {}
#     room = Room.objects.filter(name=room_name).first()
#     # images = ImageUpload.objects.filter(name=room_name).first()
#     all_messages = []
#     all_images = []
#     if request.user.is_authenticated:
#         user = User.objects.get(username=request.user.username)
#         if room:
#             # messages = Messages.objects.filter(room=room).filter(user=user)
#             # other_messages = Messages.objects.filter(room=room).filter(~Q(user=user))
#             all_messages = Messages.objects.filter(room=room)
#             all_images = ImageUpload.objects.filter(room=room).order_by('-id')
#         else:
#             room = Room(name=room_name)
#             room.save()

#     context['room_name'] = room_name
#     context['all_messages'] = all_messages
#     context['all_images'] = all_images
#     # context['image_form'] = image_form
#     # {
#     #     'room_name': room_name,
#     #     'all_messages': all_messages,
#     #     'image_form': image_form,
#     # }
#     return render(request,'chatroom.html',context)
