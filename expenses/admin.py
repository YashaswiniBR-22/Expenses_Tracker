from django.contrib import admin
from .models import Category, Expense


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at')
    search_fields = ('name', 'description')
    list_filter = ('created_at',)
    ordering = ('name',)


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('title', 'amount', 'category', 'date', 'created_at')
    search_fields = ('title', 'description', 'category__name')
    list_filter = ('category', 'date', 'created_at')
    ordering = ('-date', '-created_at')
    date_hierarchy = 'date'
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'amount', 'category', 'date')
        }),
        ('Additional Details', {
            'fields': ('description',)
        }),
    )

