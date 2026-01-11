from django.contrib import admin
from .models import Aduan, Tanggapan


@admin.register(Aduan)
class AduanAdmin(admin.ModelAdmin):
    list_display = ('judul', 'user', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('judul', 'isi')


@admin.register(Tanggapan)
class TanggapanAdmin(admin.ModelAdmin):
    list_display = ('aduan', 'admin', 'created_at')
    search_fields = ('isi',)
