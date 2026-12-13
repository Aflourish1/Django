from django.urls import path
from django.urls import path, include
from . import views

app_name = "messaging"

urlpatterns = [
    path("", views.communities, name="people"),
    path("join/", views.join, name="join"),
    path("inbox/", views.inbox, name="inbox"),
    path('heartbeat/', views.heartbeat, name='heartbeat'),
    path('communities/', views.communities, name='communities'),
    path("leave/", views.leave, name="leave"),
    path(
        "start/<uuid:profile_id>/",
        views.start_conversation,
        name="start_conversation"
    ),
    path(
        "chat/<int:conversation_id>/",
        views.chat,
        name="chat"
    ),
    path(
    'room/<slug:room_slug>/',
    views.group_chat,
    name='group_chat'
),
]
