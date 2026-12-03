from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect,get_object_or_404
from django.views import View
from .models import Audio, Video, File, Photo
from .forms import AudioForm, VideoForm, FileForm, PhotoForm


class HomeView(View):
    def get(self, request):
        return render(request, 'home.html')


class AudioView(LoginRequiredMixin, View):
    def get(self, request):
        audios = Audio.objects.all()
        return render(request, 'audio/audio.html', {
            'audios': audios
        })
class DetailAudioView(LoginRequiredMixin, View):
    def get(self, request, pk):
        audio = get_object_or_404(Audio, pk=pk)

        return render(request, 'audio/detail_audio.html', {
            'audio': audio
        })
class CreateAudioView(LoginRequiredMixin, View):
    def get(self, request):
        form = AudioForm()
        return render(request, 'audio/create_audio.html', {
            'form': form
        })

    def post(self, request):
        form = AudioForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('audio')

        return render(request, 'audio/create_audio.html', {
            'form': form
        })
class DeleteAudioView(View):
    def post(self, request, pk):
        audio = get_object_or_404(Audio, pk=pk)
        audio.delete()
        return redirect('detail_audio')

class VideoView(View):
    def get(self, request):
        videos = Video.objects.all()
        return render(request, 'video/videos.html', {
            'videos': videos
        })
class DetailVideoView(LoginRequiredMixin, View):
    def get(self, request, pk):
        video = get_object_or_404(Video, pk=pk)

        return render(
            request,
            'video/detail_video.html',
            {'video': video}
        )

class CreateVideoView(LoginRequiredMixin, View):
    def get(self, request):
        form = VideoForm()
        return render(request, 'video/create_video.html', {
            'form': form
        })

    def post(self, request):
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('video')

        return render(request, 'video/create_video.html', {
            'form': form
        })


class FileView(View):
    def get(self, request):
        files = File.objects.all()
        return render(request, 'file/file.html', {
            'files': files
        })
class DetailFileView(LoginRequiredMixin, View):
    def get(self, request, pk):
        file = get_object_or_404(File, pk=pk)

        return render(request, 'file/detail_file.html', {
            'file': file
        })

class CreateFileView(LoginRequiredMixin, View):
    def get(self, request):
        form = FileForm()
        return render(request, 'file/create_file.html', {
            'form': form
        })

    def post(self, request):
        form = FileForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('file')

        return render(request, 'file/create_file.html', {
            'form': form
        })


class PhotoView(View):
    def get(self, request):
        photos = Photo.objects.all()
        return render(request, 'photo/photo.html', {
            'photos': photos
        })
class DetailPhotoView(LoginRequiredMixin, View):
    def get(self, request, pk):
        photo = get_object_or_404(Photo, pk=pk)

        return render(request, 'photo/detail_photo.html', {
            'photo': photo
        })

class CreatePhotoView(LoginRequiredMixin, View):
    def get(self, request):
        form = PhotoForm()
        return render(request, 'photo/create_photo.html', {
            'form': form
        })

    def post(self, request):
        form = PhotoForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('photo')

        return render(request, 'photo/create_photo.html', {
            'form': form
        })
