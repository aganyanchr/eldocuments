from django.contrib import admin
from .models import Organization, Individual, Product, Proxy, ProxyItem, Order

@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ('name', 'address')
    search_fields = ('name',)

@admin.register(Individual)
class IndividualAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'middle_name', 'passport_series', 'passport_number', 'job')
    search_fields = ('last_name', 'first_name', 'passport_series', 'passport_number', 'job')
    list_filter = ('last_name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

class ProxyItemInline(admin.TabularInline):
    model = ProxyItem
    extra = 1

@admin.register(Proxy)
class ProxyAdmin(admin.ModelAdmin):
    list_display = ('organization', 'individual', 'date_from', 'date_to')
    list_filter = ('organization', 'date_from', 'date_to')
    search_fields = ('organizationname', 'individuallast_name', 'individual__first_name')
    inlines = [ProxyItemInline]



@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('organization', 'individual', 'date_create', 'date_from', 'date_to','reasons')
    list_filter = ('date_create',)
