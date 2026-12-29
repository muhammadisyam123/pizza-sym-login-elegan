from django.contrib import admin
from .models import Menu, Pesanan, ItemPesanan


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ('nama', 'harga', 'tersedia')
    list_editable = ('harga', 'tersedia')


class ItemInline(admin.TabularInline):
    model = ItemPesanan
    extra = 0


@admin.register(Pesanan)
class PesananAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'whatsapp', 'total', 'status', 'dibuat')
    list_filter = ('status',)
    inlines = [ItemInline]
    actions = ['tandai_lunas']

    @admin.action(description='Tandai LUNAS (uang sudah masuk)', permissions=['change'])
    def tandai_lunas(self, request, queryset):
        queryset.update(status='lunas')
