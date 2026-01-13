from django.contrib import admin
from django.utils.html import format_html
from .models import Deposit


@admin.register(Deposit)
class DepositAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer_link', 'deposit_type_badge', 'balance_display', 'interest_earned_display', 
                    'open_date', 'branch_link', 'status_badge']
    list_filter = ['deposit_type', 'branch', 'open_date', 'created_at']
    search_fields = ['id', 'customer__name', 'customer__id', 'branch__name']
    readonly_fields = ['created_at', 'updated_at', 'balance_display', 'interest_earned_display']
    ordering = ['-open_date']
    raw_id_fields = ['customer', 'branch']
    date_hierarchy = 'open_date'
    list_per_page = 50
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('id', 'customer', 'branch', 'deposit_type')
        }),
        ('Financial Details', {
            'fields': ('balance', 'interest_earned', 'balance_display', 'interest_earned_display')
        }),
        ('Dates', {
            'fields': ('open_date', 'created_at', 'updated_at')
        }),
    )
    
    def customer_link(self, obj):
        """Display customer as clickable link"""
        if obj.customer:
            return format_html(
                '<a href="/admin/customers/customer/{}/change/">{}</a>',
                obj.customer.id,
                obj.customer.name
            )
        return '-'
    customer_link.short_description = 'Customer'
    customer_link.admin_order_field = 'customer__name'
    
    def branch_link(self, obj):
        """Display branch as clickable link"""
        if obj.branch:
            return format_html(
                '<a href="/admin/branches/branch/{}/change/">{}</a>',
                obj.branch.id,
                obj.branch.name
            )
        return '-'
    branch_link.short_description = 'Branch'
    branch_link.admin_order_field = 'branch__name'
    
    def deposit_type_badge(self, obj):
        """Display deposit type with color badge"""
        colors = {
            'Savings': 'blue',
            'Checking': 'green',
            'Fixed': 'purple'
        }
        color = colors.get(obj.deposit_type, 'gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px; font-size: 11px;">{}</span>',
            color,
            obj.deposit_type
        )
    deposit_type_badge.short_description = 'Type'
    deposit_type_badge.admin_order_field = 'deposit_type'
    
    def balance_display(self, obj):
        """Format balance as currency"""
        if obj.balance is None:
            return '-'
        formatted_balance = f"${float(obj.balance):,.2f}"
        return format_html('<strong style="color: green; font-size: 14px;">{}</strong>', formatted_balance)
    balance_display.short_description = 'Balance (Formatted)'
    
    def interest_earned_display(self, obj):
        """Format interest earned as currency"""
        if obj.interest_earned is None:
            return '-'
        formatted_interest = f"${float(obj.interest_earned):,.2f}"
        return format_html('<strong style="color: blue;">{}</strong>', formatted_interest)
    interest_earned_display.short_description = 'Interest (Formatted)'
    
    def status_badge(self, obj):
        """Display status badge (placeholder for future status field)"""
        return format_html(
            '<span style="background-color: green; color: white; padding: 3px 8px; border-radius: 3px; font-size: 11px;">{}</span>',
            'Active'
        )
    status_badge.short_description = 'Status'
