from django.contrib import admin
from django.utils.html import format_html
from django.utils import timezone
from .models import Loan


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer_link', 'loan_type_badge', 'amount_display', 'interest_rate', 
                    'status_badge', 'defaulted_badge', 'approval_date', 'due_date', 'days_remaining']
    list_filter = ['loan_type', 'status', 'defaulted', 'approval_date', 'due_date']
    search_fields = ['id', 'customer__name', 'customer__id']
    readonly_fields = ['created_at', 'updated_at', 'amount_display', 'days_remaining', 'defaulted_badge']
    ordering = ['-approval_date']
    raw_id_fields = ['customer']
    date_hierarchy = 'approval_date'
    list_per_page = 50
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('id', 'customer', 'loan_type')
        }),
        ('Financial Details', {
            'fields': ('amount', 'amount_display', 'interest_rate')
        }),
        ('Status & Dates', {
            'fields': ('status', 'defaulted', 'defaulted_badge', 'approval_date', 'due_date', 'paid_date', 'days_late', 'days_remaining')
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
    
    def loan_type_badge(self, obj):
        """Display loan type with color badge"""
        colors = {
            'Personal': 'blue',
            'Business': 'purple'
        }
        color = colors.get(obj.loan_type, 'gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px; font-size: 11px;">{}</span>',
            color,
            obj.loan_type
        )
    loan_type_badge.short_description = 'Type'
    loan_type_badge.admin_order_field = 'loan_type'
    
    def amount_display(self, obj):
        """Format amount as currency"""
        if obj.amount is None:
            return '-'
        formatted_amount = f"${float(obj.amount):,.2f}"
        return format_html('<strong style="color: #2563eb; font-size: 14px;">{}</strong>', formatted_amount)
    amount_display.short_description = 'Amount (Formatted)'
    
    def status_badge(self, obj):
        """Display status with color badge"""
        colors = {
            'Paid': 'green',
            'Active': 'blue',
            'Late': 'orange',
            'Default': 'red'
        }
        color = colors.get(obj.status, 'gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px; font-size: 11px; font-weight: bold;">{}</span>',
            color,
            obj.status
        )
    status_badge.short_description = 'Status'
    status_badge.admin_order_field = 'status'
    
    def defaulted_badge(self, obj):
        """Display defaulted status with badge"""
        if obj.defaulted:
            return format_html(
                '<span style="background-color: red; color: white; padding: 5px 10px; border-radius: 5px; font-weight: bold;">{}</span>',
                'DEFAULTED'
            )
        return format_html(
            '<span style="background-color: green; color: white; padding: 5px 10px; border-radius: 5px;">{}</span>',
            'Good'
        )
    defaulted_badge.short_description = 'Default Status'
    
    def days_remaining(self, obj):
        """Calculate and display days remaining until due date"""
        if obj.due_date:
            today = timezone.now().date()
            if obj.due_date > today:
                days = (obj.due_date - today).days
                return format_html(
                    '<span style="color: {}; font-weight: bold;">{} days</span>',
                    'green' if days > 30 else 'orange' if days > 7 else 'red',
                    days
                )
            elif obj.due_date < today:
                days = (today - obj.due_date).days
                return format_html(
                    '<span style="color: red; font-weight: bold;">Overdue by {} days</span>',
                    days
                )
            else:
                return format_html('<span style="color: red; font-weight: bold;">{}</span>', 'Due Today')
        return '-'
    days_remaining.short_description = 'Days Remaining'
