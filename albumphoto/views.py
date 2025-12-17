import os
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from .form import MyAlbumForm, MyPhotoForm
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from django.views.generic.edit import DeleteView
from django.views.generic import View
from django.contrib.auth.models import User
from .models import Album, MyPhoto
from django.urls import reverse_lazy
from django.core.exceptions import PermissionDenied


# Create your views here.
@method_decorator(login_required, name='dispatch')
class CreateAlbum(View):
    def get(self, request):
        form = MyAlbumForm
        if request.method == "GET":
            return render(request, 'albumphoto/createalbum.html', {"form":form})
    def post(self, request):
        form = MyAlbumForm(request.POST)
        if form.is_valid():
            new_album = form.save(commit=False)
            new_album.name_user_album = request.user
            new_album.save()
           
            return redirect('displayalbum')

@method_decorator(login_required, name='dispatch')
class UpLoadPhoto(View):

    def get(self, request):
        user_instance = request.user
        if request.method == "GET":
            return render(request, 'albumphoto/uploadphoto.html', {"form":MyPhotoForm(user=user_instance)})
        
    def post(self, request):
        user_instance = request.user
        #albums = Album.objects.filter(user=user_instance)
        form = MyPhotoForm(request.POST, request.FILES, user=user_instance)
        if form.is_valid():
            album = form.cleaned_data['album']
            files = request.FILES.getlist('photo')

            for f in files:
                #saved images files, remplace form.save()
                MyPhoto.objects.create(album=album, photo=f)

            return redirect('displayalbum')
        else:
            return render(request, 'albumphoto/uploadphoto.html', {"form": form})

def display_album(request):

    user_instance = request.user
    albums = Album.objects.filter(name_user_album_id=user_instance)
    return render(request, 'albumphoto/displayalbum.html', {"albums":albums, "user_instance":user_instance})


def display_photos(request, id):
    album = get_object_or_404(Album, id=id)
    photos = MyPhoto.objects.filter(album=album)

    paginator = Paginator(photos, 8)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    custom_range = page_obj.paginator.get_elided_page_range(page_obj.number, on_each_side=1, on_ends=1)
    return render(request, 'albumphoto/displayphoto.html', {"album":album, 
                                                            "page_obj":page_obj, 
                                                            "custom_range": custom_range})


class DeletePhoto(DeleteView):
    model = MyPhoto
    success_url = reverse_lazy('displayalbum')

    
class DeleteAlbum(DeleteView):
    model = Album
    success_url = reverse_lazy('displayalbum')


