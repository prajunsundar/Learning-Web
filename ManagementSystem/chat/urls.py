from django.urls import path
from .views import *

app_name='chat'

urlpatterns = [
    path("room/<int:partner_id>/", chat_room, name="chat_room"),
    path("messages/<int:partner_id>/",fetch_messages, name="fetch_messages"),
]