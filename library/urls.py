from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from .views import (
    HomeView,
    AudioView, CreateAudioView,
    VideoView, CreateVideoView,
    FileView,  CreateFileView,
    PhotoView, CreatePhotoView
)

urlpatterns = [
    path(
        'login/',
        LoginView.as_view(
            template_name='login.html',
            redirect_authenticated_user= True,
        ),
        name='login'

    ),

    path('logout/',LogoutView.as_view(), name='logout'),
    path('', HomeView.as_view(),name='home'),
    path('audio/', AudioView.as_view(), name='audio'),
    path('audio/create', CreateAudioView.as_view(), name='create_audio'),
    path('video/', VideoView.as_view(), name='video'),
    path('video/create', CreateVideoView.as_view(), name='create_video'),
    path('file/', FileView.as_view(), name='file'),
    path('file/create', CreateFileView.as_view(), name='create_file'),
    path('photo/', PhotoView.as_view(), name='photo'),
    path('photo/create', CreatePhotoView.as_view(), name='create_photo'),

]