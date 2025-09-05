from django.urls import path
from .views import AcceptView, FriendListView, UserListView,RequestView,RequestListView
                    

urlpatterns = [
    path('users-list/',UserListView.as_view(),name='users'),
    path('request/',RequestView.as_view(),name='request'),
    path('requests-list/',RequestListView.as_view(),name='requests'),
    path('accept/',AcceptView.as_view(),name='accept'),
    path('friends/',FriendListView.as_view(),name='friends-list'),
]