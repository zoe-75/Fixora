from django.contrib import admin
from .models import Issue, Cause, Fix

class CauseInline(admin.TabularInline):
    model = Cause
    extra = 1

class FixInline(admin.TabularInline):
    model = Fix
    extra = 1

@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")
    inlines = [CauseInline, FixInline]

admin.site.register(Cause)
admin.site.register(Fix)