from django.contrib import admin
from .models import Project

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'status', 'created_by', 'start_date', 'end_date')
    list_filter = ('status', 'created_by')
    search_fields = ('name', 'description')
    filter_horizontal = ('members',)
    date_hierarchy = 'created_at'
