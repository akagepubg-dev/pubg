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
class DetailAudioView(View):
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
    def get(self, request, pk):
        audio = get_object_or_404(Audio, pk=pk)
        return render(request, 'audio/delete_audio.html', {
           'audio': audio
        })
    def post(self, request, pk):
        audio = get_object_or_404(Audio, pk=pk)
        audio.delete()
        return redirect('audio')


class UpdateAudioView(LoginRequiredMixin, View):
    def get(self, request, pk):
        audio = get_object_or_404(Audio, pk=pk)
        form = AudioForm(instance=audio)

        return render(
            request,
            'audio/update_audio.html',
            {
                'form': form
            }
        )

    def post(self, request, pk):
        audio = get_object_or_404(Audio, pk=pk)
        form = AudioForm(request.POST, request.FILES, instance=audio)

        if form.is_valid():
            form.save()
            return redirect('audio')

        return render(
            request,
            'audio/update_audio.html',
            {
                'form': form
            }
        )

class VideoView(LoginRequiredMixin ,View):
    def get(self, request):
        videos = Video.objects.all()
        return render(request, 'video/videos.html', {
            'videos': videos
        })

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
class DetailVideoView(View):
    def get(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        return render(
            request,
            'video/detail_video.html',
            {'video': video}
        )
class DeleteVideoView(View):
    def get(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        return render(request, 'video/delete_video.html',
                      {'video': video}
                      )
    def post(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        video.delete()
        return redirect('video')

class UpdateVideoView(LoginRequiredMixin, View):
    def get(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        form = VideoForm(instance=video)
        return render(
            request,
            'video/update_video.html',
            {
                'form': form
            }
        )
    def post(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        form = VideoForm(request.POST, request.FILES, instance=video)
        if form.is_valid():
            form.save()
            return redirect('video')


class FileView(LoginRequiredMixin ,View):
    def get(self, request):
        files = File.objects.all()
        return render(request, 'file/file.html', {
            'files': files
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
class DetailFileView(View):
    def get(self, request, pk):
        file = get_object_or_404(File, pk=pk)
        return render(
            request,
            'file/detail_file.html',
            {'file': file}
        )

class DeleteFileView(View):
    def get(self, request, pk):
        return render(
            request,
            'file/delete_file.html',
            {'file': pk}
        )
    def post(self, request, pk):
        file = get_object_or_404(File, pk=pk)
        file.delete()
        return redirect('file')
class UpdateFileView(LoginRequiredMixin, View):
    def get(self, request, pk):
        file = get_object_or_404(File, pk=pk)
        form = FileForm(instance=file)

        return render(
            request,
            'file/update_file.html',
            {
                'form': form
            }
        )

    def post(self, request, pk):
        file = get_object_or_404(File, pk=pk)
        form = FileForm(request.POST, request.FILES, instance=file)

        if form.is_valid():
            form.save()
            return redirect('file')

        return render(
            request,
            'file/update_file.html',
            {
                'form': form
            }
        )
class PhotoView(View):
    def get(self, request):
        photos = Photo.objects.all()
        return render(request, 'photo/photo.html', {
            'photos': photos
        })
class DetailPhotoView(View):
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
class DetailPhoto(View):
    def get(self, request, pk):
        photo = get_object_or_404(Photo, pk=pk)
        return request(
            'photo/detail_photo.html',
            {'photo': photo}

        )
class DeletePhotoView(View):
    def get(self, request, pk):
        photo = get_object_or_404(Photo, pk=pk)
        return render(
            request,
            'photo/delete_photo.html',
            {'photo': photo}
        )
    def post(self, request, pk):
        photo = get_object_or_404(Photo, pk=pk)
        photo.delete()
        return redirect('photo')

class UpdatePhotoView(LoginRequiredMixin, View):
    def get(self, request, pk):
        photo = get_object_or_404(Photo, pk=pk)
        form = PhotoForm(instance=photo)
        return render(
            request,
            'photo/update_photo.html',
            {'form': form}

        )
    def post(self, request, pk):
        photo = get_object_or_404(Photo, pk=pk)
        form = PhotoForm(request.POST, request.FILES, instance=photo)
        if form.is_valid():
            form.save()

            return redirect('photo')