# admin.py

# Registers models with Django's built-in admin panel so you can add/edit/delete data via a web UI.

from django.contrib import admin
from .models import Choice, Question, InsecureUser

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3

class QuestionAdmin(admin.ModelAdmin):
    fieldsets = [
    (None,               {'fields': ['question_text']}),
    ('Date information', {'fields': ['pub_date'], 'classes': ['collapse']}),
    ]
    inlined = [ChoiceInline]
    list_display = ('question_text', 'pub_date', 'was_published_recently')
    list_filter = ['pub_date']
    search_fields = ['question_text']

admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)

@admin.register(InsecureUser)
class InsecureUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'password')