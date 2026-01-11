from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponseForbidden
from django.contrib.auth.models import User

from .models import Aduan, Tanggapan


@login_required
def aduan_list(request):
    aduans = Aduan.objects.filter(user=request.user)
    return render(request, 'aduan/list.html', {'aduans': aduans})


@login_required
def aduan_create(request):
    if request.method == 'POST':
        judul = request.POST.get('judul')
        isi = request.POST.get('isi')
        foto = request.FILES.get('foto')

        Aduan.objects.create(
            user=request.user,
            judul=judul,
            isi=isi,
            foto=foto
        )
        return redirect('aduan_list')

    return render(request, 'aduan/create.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')

    return render(request, 'auth/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def admin_aduan_list(request):
    if not request.user.is_staff:
        return HttpResponseForbidden()

    aduans = Aduan.objects.all()
    return render(request, 'admin/aduan_list.html', {'aduans': aduans})


@login_required
def admin_aduan_detail(request, aduan_id):
    if not request.user.is_staff:
        return HttpResponseForbidden()

    aduan = Aduan.objects.get(id=aduan_id)

    if request.method == 'POST':
        isi = request.POST.get('isi')

        Tanggapan.objects.create(
            aduan=aduan,
            petugas=request.user,
            isi=isi
        )

        aduan.status = 'selesai'
        aduan.save()

    tanggapans = Tanggapan.objects.filter(aduan=aduan)
    return render(request, 'admin/aduan_detail.html', {
        'aduan': aduan,
        'tanggapans': tanggapans
    })


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'auth/register.html', {
                'error': 'Username sudah digunakan'
            })

        user = User.objects.create_user(
            username=username,
            password=password
        )

        login(request, user)
        return redirect('home')

    return render(request, 'auth/register.html')

def about_view(request):
    return render(request, 'public/about.html')


def gallery_view(request):
    return render(request, 'public/gallery.html')

def home_view(request):
    return render(request, 'public/home.html')


