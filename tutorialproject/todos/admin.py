from django.contrib import admin

from .models import Person, Todo

admin.site.register(Person)


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "done",
        "deadline",
        "importance",
    )
    search_fields = ("title",)
    list_filter = (
        "deadline",
        "importance",
    )
