from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from .views import (
    HomeView,
    AudioView, CreateAudioView, DetailAudioView,DeleteAudioView,
    VideoView, CreateVideoView, DetailVideoView,
    FileView,  CreateFileView, DetailFileView,
    PhotoView, CreatePhotoView, DetailPhotoView
)

urlpatterns = [
    path('login/',LoginView.as_view(template_name='login.html',redirect_authenticated_user= True,),name='login'),

    path('logout/',LogoutView.as_view(), name='logout'),
    path('', HomeView.as_view(),name='home'),

    path('audio/', AudioView.as_view(), name='audio'),
    path('audio/detail',DetailAudioView.as_view(),name='audio_detail'),
    path('audio/create', CreateAudioView.as_view(), name='create_audio'),
    path('audio/delete/<int:pk>/', DeleteAudioView.as_view(), name='delete_audio'),

    path('video/', VideoView.as_view(), name='video'),
    path('video/detail',DetailVideoView.as_view(),name='video_detail'),
    path('video/create', CreateVideoView.as_view(), name='create_video'),

    path('file/', FileView.as_view(), name='file'),
    path('file/detail',DetailFileView.as_view(),name='file_detail'),
    path('file/create', CreateFileView.as_view(), name='create_file'),

    path('photo/', PhotoView.as_view(), name='photo'),
    path('photo/detail',DetailPhotoView.as_view(),name='photo_detail'),
    path('photo/create', CreatePhotoView.as_view(), name='create_photo'),

]