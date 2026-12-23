from django.urls import re_path

from . import consumers

websocket_urlpatterns = [
    re_path(r'ws/chatt/room/(?P<room_name>[^/]+)/$', consumers.ChatRoomConsumer.as_asgi()), 
]

# [^/]+ matches any room name, the same as <str:room_name> in urls.py. The page percent-encodes the name and the server decodes it.
# $ symbol ends the string...
# the room_name is just the naming convention. to name the group. # if we don't use that, then it will be unnamed.
