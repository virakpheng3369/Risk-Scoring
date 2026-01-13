from django.contrib import admin
from django.utils.html import format_html
from .models import Customer, RiskScore


class RiskScoreInline(admin.StackedInline):
    """Inline admin for RiskScore"""
    model = RiskScore
    extra = 0
    readonly_fields = ['created_at', 'last_updated']
    fields = ('risk_score', 'risk_level', 'factors', 'last_updated', 'created_at')


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'age', 'income_display', 'location', 'branch_link', 'account_type_badge', 
                    'status_badge', 'credit_history_badge', 'join_date', 'risk_level_display']
    list_filter = ['status', 'account_type', 'credit_history', 'employment_status', 'branch', 'location', 'join_date']
    search_fields = ['id', 'name', 'location', 'branch__name']
    readonly_fields = ['created_at', 'updated_at', 'risk_level_display']
    ordering = ['name']
    date_hierarchy = 'join_date'
    list_per_page = 50
    raw_id_fields = ['branch']
    inlines = [RiskScoreInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('id', 'name', 'age', 'income', 'location', 'branch')
        }),
        ('Account Details', {
            'fields': ('account_type', 'join_date', 'status')
        }),
        ('Credit Information', {
            'fields': ('credit_history', 'late_payments', 'employment_status')
        }),
        ('Risk Assessment', {
            'fields': ('risk_level_display',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def income_display(self, obj):
        """Format income as currency"""
        if obj.income is None:
            return '-'
        formatted_income = f"${float(obj.income):,.2f}"
        return format_html('<strong>{}</strong>', formatted_income)
    income_display.short_description = 'Income'
    income_display.admin_order_field = 'income'
    
    def account_type_badge(self, obj):
        """Display account type with color badge"""
        colors = {
            'Savings': 'blue',
            'Checking': 'green',
            'Business': 'purple'
        }
        color = colors.get(obj.account_type, 'gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px; font-size: 11px;">{}</span>',
            color,
            obj.account_type
        )
    account_type_badge.short_description = 'Account Type'
    account_type_badge.admin_order_field = 'account_type'
    
    def status_badge(self, obj):
        """Display status with color badge"""
        colors = {
            'Active': 'green',
            'Inactive': 'red'
        }
        color = colors.get(obj.status, 'gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px; font-size: 11px;">{}</span>',
            color,
            obj.status
        )
    status_badge.short_description = 'Status'
    status_badge.admin_order_field = 'status'
    
    def credit_history_badge(self, obj):
        """Display credit history with color badge"""
        colors = {
            'Excellent': 'green',
            'Good': 'blue',
            'Fair': 'orange',
            'Poor': 'red'
        }
        color = colors.get(obj.credit_history, 'gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px; font-size: 11px;">{}</span>',
            color,
            obj.credit_history
        )
    credit_history_badge.short_description = 'Credit History'
    credit_history_badge.admin_order_field = 'credit_history'
    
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
    
    def risk_level_display(self, obj):
        """Display risk level from related RiskScore"""
        try:
            risk_score = obj.risk_score
            colors = {
                'Low': 'green',
                'Medium': 'orange',
                'High': 'red'
            }
            color = colors.get(risk_score.risk_level, 'gray')
            return format_html(
                '<div style="margin: 5px 0;">'
                '<span style="background-color: {}; color: white; padding: 5px 12px; border-radius: 5px; font-weight: bold; font-size: 12px;">'
                'Score: {} ({})'
                '</span>'
                '</div>',
                color,
                risk_score.risk_score,
                risk_score.risk_level
            )
        except:
            return format_html('<span style="color: gray;">{}</span>', 'No risk score')
    risk_level_display.short_description = 'Risk Assessment'


@admin.register(RiskScore)
class RiskScoreAdmin(admin.ModelAdmin):
    list_display = ['customer_link', 'risk_score', 'risk_level_badge', 'factors_count', 'last_updated']
    list_filter = ['risk_level', 'last_updated', 'created_at']
    search_fields = ['customer__name', 'customer__id']
    readonly_fields = ['created_at', 'last_updated', 'factors_display']
    ordering = ['-risk_score']
    raw_id_fields = ['customer']
    date_hierarchy = 'last_updated'
    list_per_page = 50
    
    fieldsets = (
        ('Customer', {
            'fields': ('customer',)
        }),
        ('Risk Assessment', {
            'fields': ('risk_score', 'risk_level', 'factors_display')
        }),
        ('Timestamps', {
            'fields': ('last_updated', 'created_at'),
            'classes': ('collapse',)
        }),
    )
    
    def customer_link(self, obj):
        """Display customer as clickable link"""
        return format_html(
            '<a href="/admin/customers/customer/{}/change/">{}</a>',
            obj.customer.id,
            obj.customer.name
        )
    customer_link.short_description = 'Customer'
    customer_link.admin_order_field = 'customer__name'
    
    def risk_level_badge(self, obj):
        """Display risk level with color badge"""
        colors = {
            'Low': 'green',
            'Medium': 'orange',
            'High': 'red'
        }
        color = colors.get(obj.risk_level, 'gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 5px 12px; border-radius: 5px; font-weight: bold;">{}</span>',
            color,
            obj.risk_level
        )
    risk_level_badge.short_description = 'Risk Level'
    risk_level_badge.admin_order_field = 'risk_level'
    
    def factors_count(self, obj):
        """Display number of risk factors"""
        count = len(obj.factors) if obj.factors else 0
        return format_html('<strong>{}</strong>', count)
    factors_count.short_description = 'Factors Count'
    
    def factors_display(self, obj):
        """Display risk factors as formatted list"""
        if obj.factors:
            factors_html = '<ul style="margin: 0; padding-left: 20px;">'
            for factor in obj.factors:
                factors_html += f'<li style="margin: 5px 0;">{factor}</li>'
            factors_html += '</ul>'
            from django.utils.safestring import mark_safe
            return mark_safe(factors_html)
        return '-'
    factors_display.short_description = 'Risk Factors'
