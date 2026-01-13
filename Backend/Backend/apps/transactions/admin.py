from django.contrib import admin
from django.utils.html import format_html
from .models import Transaction


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer_link', 'type_badge', 'amount_display', 'date', 'branch_link', 'status_badge', 'created_at']
    list_filter = ['type', 'status', 'branch', 'date', 'created_at']
    search_fields = ['id', 'customer__name', 'customer__id', 'branch__name']
    readonly_fields = ['created_at', 'updated_at', 'amount_display']
    ordering = ['-date', '-created_at']
    raw_id_fields = ['customer', 'branch']
    date_hierarchy = 'date'
    list_per_page = 50
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('id', 'customer', 'branch', 'type')
        }),
        ('Transaction Details', {
            'fields': ('amount', 'amount_display', 'date', 'status')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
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
    
    def type_badge(self, obj):
        """Display transaction type with color badge"""
        colors = {
            'Deposit': 'green',
            'Withdrawal': 'red',
            'Transfer': 'blue',
            'Loan Payment': 'purple'
        }
        color = colors.get(obj.type, 'gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px; font-size: 11px; font-weight: bold;">{}</span>',
            color,
            obj.type
        )
    type_badge.short_description = 'Type'
    type_badge.admin_order_field = 'type'
    
    def amount_display(self, obj):
        """Format amount as currency with color based on type"""
        if obj.amount is None:
            return '-'
        color = 'green' if obj.type in ['Deposit', 'Loan Payment'] else 'red' if obj.type == 'Withdrawal' else 'blue'
        formatted_amount = f"${float(obj.amount):,.2f}"
        return format_html(
            '<strong style="color: {}; font-size: 14px;">{}</strong>',
            color,
            formatted_amount
        )
    amount_display.short_description = 'Amount (Formatted)'
    
    def status_badge(self, obj):
        """Display status with color badge"""
        colors = {
            'Completed': 'green',
            'Pending': 'orange',
            'Failed': 'red'
        }
        color = colors.get(obj.status, 'gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px; font-size: 11px;">{}</span>',
            color,
            obj.status
        )
    status_badge.short_description = 'Status'
    status_badge.admin_order_field = 'status'
