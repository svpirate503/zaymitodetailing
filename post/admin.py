from django.contrib import admin

from .models import BeforeAfter, Testimonial


@admin.register(BeforeAfter)
class BeforeAfterAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'updated_at', 'is_active', 'order')
    list_filter = ('is_active', 'created_at', 'updated_at')
    search_fields = ('title', 'description')
    list_editable = ('is_active', 'order')
    list_per_page = 10
    ordering = ('order', '-created_at')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        (None, {'fields': ('title', 'description')}),
        ('Images', {'fields': ('before_image', 'after_image')}),
        ('Status', {'fields': ('is_active', 'order')}),
    )


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'rating', 'is_published', 'created_at')
    list_filter = ('is_published', 'rating', 'created_at')
    search_fields = ('name', 'comment')
    list_editable = ('is_published',)
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
    list_per_page = 20