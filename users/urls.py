from django.urls import path
from .views import UserListView, UserProfileView

urlpatterns = [
    path("users/", UserListView.as_view(), name="user-list"),   # get list of users (admin only) or create new user
    path("me/", UserProfileView.as_view(), name="user-profile") # get the logged-in user's details
]