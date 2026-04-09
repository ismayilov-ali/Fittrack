from django.contrib import admin
from .models import FitnessEntry, UserProfile


@admin.register(FitnessEntry)
class FitnessEntryAdmin(admin.ModelAdmin):
    list_display = ['user', 'date', 'weight', 'height', 'bf_percentage', 'vtaper', 'lbm']
    list_filter = ['gender', 'date', 'user']
    search_fields = ['user__username']
    readonly_fields = ['bf_percentage', 'lbm', 'vtaper', 'bmi']
    ordering = ['-date']


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'goal', 'created_at']
    search_fields = ['user__username', 'goal']
