from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Count, Sum
from .models import Branch


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'location', 'status_badge', 'opened_date', 'customer_count', 'total_deposits_display', 'created_at']
    list_filter = ['status', 'location', 'opened_date', 'created_at']
    search_fields = ['id', 'name', 'location']
    readonly_fields = ['created_at', 'updated_at', 'customer_count', 'total_deposits_display', 'total_loans_display']
    ordering = ['name']
    date_hierarchy = 'opened_date'
    list_per_page = 25
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('id', 'name', 'location', 'status')
        }),
        ('Dates', {
            'fields': ('opened_date', 'created_at', 'updated_at')
        }),
        ('Statistics (Read-only)', {
            'fields': ('customer_count', 'total_deposits_display', 'total_loans_display'),
            'classes': ('collapse',)
        }),
    )
    
    def status_badge(self, obj):
        """Display status with color badge"""
        colors = {
            'Active': 'green',
            'Inactive': 'red'
        }
        color = colors.get(obj.status, 'gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 3px; font-weight: bold;">{}</span>',
            color,
            obj.status
        )
    status_badge.short_description = 'Status'
    
    def customer_count(self, obj):
        """Display total customer count"""
        count = obj.customers.count()
        return format_html('<strong>{}</strong>', count)
    customer_count.short_description = 'Total Customers'
    
    def total_deposits_display(self, obj):
        """Display total deposits with formatting"""
        total = sum(deposit.balance for deposit in obj.deposits.all())
        formatted_total = f"${float(total):,.2f}"
        return format_html('<strong>{}</strong>', formatted_total)
    total_deposits_display.short_description = 'Total Deposits'
    
    def total_loans_display(self, obj):
        """Display total loans count"""
        from apps.customers.models import Customer
        customers = Customer.objects.filter(branch=obj)
        from apps.loans.models import Loan
        count = Loan.objects.filter(customer__in=customers).count()
        return format_html('<strong>{}</strong>', count)
    total_loans_display.short_description = 'Total Loans'
