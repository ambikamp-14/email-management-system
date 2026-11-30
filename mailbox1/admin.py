from django.contrib import admin
from .models import Email, Contact


@admin.register(Email)
class EmailAdmin(admin.ModelAdmin):

    list_display = (
        'subject',
        'sender',
        'recipient',
        'folder',
        'read',
        'starred',
        'created_at',
    )

    list_filter = (
        'folder',
        'read',
        'starred',
        'category',
    )

    search_fields = (
        'subject',
        'sender',
        'recipient',
        'body',
    )


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'phone',
        'owner',
    )

    search_fields = (
        'name',
        'email',
    )