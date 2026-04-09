import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.contrib.auth.models import User

from .models import FitnessEntry, UserProfile
from .forms import RegistrationForm, LoginForm, FitnessEntryForm, UserProfileForm
from .calculations import perform_all_calculations


def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Xoş gəldiniz, {user.username}! Hesabınız yaradıldı.')
            return redirect('dashboard')
        else:
            messages.error(request, 'Forma məlumatlarını yoxlayın.')
    else:
        form = RegistrationForm()

    return render(request, 'tracker/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Xoş gəldiniz, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'İstifadəçi adı və ya şifrə səhvdir.')
    else:
        form = LoginForm()

    return render(request, 'tracker/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'Hesabdan çıxış edildi.')
    return redirect('login')


@login_required
def dashboard(request):
    entries = FitnessEntry.objects.filter(user=request.user).order_by('-date')
    latest = entries.first()

    # Chart data (son 10 ölçü)
    chart_entries = list(entries[:10])[::-1]
    chart_labels = [e.date.strftime('%d.%m') for e in chart_entries]
    chart_bf = [e.bf_percentage for e in chart_entries]
    chart_weight = [e.weight for e in chart_entries]
    chart_lbm = [e.lbm for e in chart_entries]
    chart_vtaper = [e.vtaper for e in chart_entries]

    context = {
        'entries': entries[:8],
        'latest': latest,
        'total_entries': entries.count(),
        'chart_labels': json.dumps(chart_labels),
        'chart_bf': json.dumps(chart_bf),
        'chart_weight': json.dumps(chart_weight),
        'chart_lbm': json.dumps(chart_lbm),
        'chart_vtaper': json.dumps(chart_vtaper),
    }

    if entries.count() >= 2:
        prev = entries[1]
        context['weight_change'] = round(latest.weight - prev.weight, 1)
        context['bf_change'] = round((latest.bf_percentage or 0) - (prev.bf_percentage or 0), 1)

    return render(request, 'tracker/dashboard.html', context)


@login_required
def add_entry(request):
    if request.method == 'POST':
        form = FitnessEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user

            data = form.cleaned_data
            results = perform_all_calculations(
                gender=data['gender'],
                height=data['height'],
                weight=data['weight'],
                neck=data['neck'],
                waist=data['waist'],
                shoulder=data['shoulder'],
                hip=data.get('hip'),
            )

            entry.bf_percentage = results['bf_percentage']
            entry.lbm = results['lbm']
            entry.vtaper = results['vtaper']
            entry.bmi = results['bmi']
            entry.save()

            messages.success(request, '✅ Ölçüləriniz uğurla saxlanıldı!')
            return redirect('entry_detail', pk=entry.pk)
        else:
            messages.error(request, 'Forma məlumatlarını düzgün daxil edin.')
    else:
        form = FitnessEntryForm()

    return render(request, 'tracker/add_entry.html', {'form': form})


@login_required
def entry_detail(request, pk):
    entry = get_object_or_404(FitnessEntry, pk=pk, user=request.user)

    # Əvvəlki ölçü ilə müqayisə
    prev_entries = FitnessEntry.objects.filter(
        user=request.user, date__lt=entry.date
    ).order_by('-date')
    prev_entry = prev_entries.first()

    context = {
        'entry': entry,
        'prev_entry': prev_entry,
    }
    return render(request, 'tracker/entry_detail.html', context)


@login_required
def delete_entry(request, pk):
    entry = get_object_or_404(FitnessEntry, pk=pk, user=request.user)
    if request.method == 'POST':
        entry.delete()
        messages.success(request, 'Ölçü silindi.')
    return redirect('dashboard')


@login_required
def profile(request):
    user = request.user
    profile_obj, created = UserProfile.objects.get_or_create(user=user)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile_obj)
        if form.is_valid():
            user.first_name = form.cleaned_data.get('first_name', '')
            user.last_name = form.cleaned_data.get('last_name', '')
            user.email = form.cleaned_data.get('email', '')
            user.save()
            form.save()
            messages.success(request, 'Profil yeniləndi!')
            return redirect('profile')
    else:
        form = UserProfileForm(
            instance=profile_obj,
            initial={
                'first_name': user.first_name,
                'last_name': user.last_name,
                'email': user.email,
            }
        )

    entries = FitnessEntry.objects.filter(user=user)
    context = {
        'form': form,
        'profile': profile_obj,
        'total_entries': entries.count(),
        'latest_entry': entries.first(),
    }
    return render(request, 'tracker/profile.html', context)


@login_required
def history(request):
    entries = FitnessEntry.objects.filter(user=request.user).order_by('-date')
    return render(request, 'tracker/history.html', {'entries': entries})


@login_required
def chart_data_api(request):
    """Chart.js üçün JSON data"""
    entries = list(FitnessEntry.objects.filter(user=request.user).order_by('date')[:30])
    data = {
        'labels': [e.date.strftime('%d.%m.%Y') for e in entries],
        'bf': [e.bf_percentage for e in entries],
        'weight': [e.weight for e in entries],
        'lbm': [e.lbm for e in entries],
        'vtaper': [e.vtaper for e in entries],
    }
    return JsonResponse(data)
