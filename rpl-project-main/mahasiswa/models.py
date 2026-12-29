import uuid

from django.core.validators import FileExtensionValidator
from django.db import models
from django.templatetags.static import static

class Mahasiswa(models.Model):
    nim = models.CharField(max_length=15, unique=True)
    nama = models.CharField(max_length=100)
    programstudi = models.CharField(max_length=50)
    angkatan = models.IntegerField(default=2025)

    def __str__(self):
        return f"{self.nim} - {self.nama}"

class Menu(models.Model):
    nama = models.CharField(max_length=100)
    deskripsi = models.TextField(blank=True)
    harga = models.PositiveIntegerField()
    gambar = models.FileField(upload_to='menu/', blank=True,
        validators=[FileExtensionValidator(['jpg', 'jpeg', 'png', 'webp'])])
    gambar_statis = models.CharField(max_length=200, blank=True, editable=False)
    tersedia = models.BooleanField(default=True)

    @property
    def url_gambar(self):
        if self.gambar:
            return self.gambar.url
        return static(self.gambar_statis or 'mahasiswa/img/pizza-hero.webp')

    def __str__(self):
        return self.nama


class Pesanan(models.Model):
    STATUS = [('belum', 'Belum dibayar'), ('menunggu', 'Menunggu verifikasi'), ('lunas', 'Lunas')]
    kode = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    nama = models.CharField(max_length=100)
    whatsapp = models.CharField(max_length=20)
    alamat = models.TextField()
    total = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=10, choices=STATUS, default='belum')
    dibuat = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'#{self.pk} - {self.nama}'


class ItemPesanan(models.Model):
    pesanan = models.ForeignKey(Pesanan, on_delete=models.CASCADE, related_name='item')
    nama_menu = models.CharField(max_length=100)
    harga = models.PositiveIntegerField()
    jumlah = models.PositiveIntegerField()

    @property
    def subtotal(self):
        return self.harga * self.jumlah
