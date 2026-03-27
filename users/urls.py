from django.urls import path
from .views import UserCreateView, UserDetailView

urlpatterns = [
    path("", UserCreateView.as_view()),  # POST /users
    path("<str:user_id>", UserDetailView.as_view()),  # GET, PUT
]