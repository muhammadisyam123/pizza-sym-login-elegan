import json

from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.staticfiles import finders
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from .models import ItemPesanan, Menu, Pesanan

QRIS = 'mahasiswa/img/qris.png'


def index(request):
    return render(request, 'mahasiswa/index.html', {'menu': Menu.objects.filter(tersedia=True)})


def buat_pesanan(request):
    if request.method != 'POST':
        return redirect('index')
    data = {k: request.POST.get(k, '').strip() for k in ('nama', 'whatsapp', 'alamat')}
    try:
        cart = {int(k): int(v) for k, v in json.loads(request.POST.get('cart', '')).items()}
    except (ValueError, TypeError, AttributeError):
        cart = {}
    # Harga diambil dari database, bukan dari browser pembeli.
    pilihan = [(m, cart[m.pk]) for m in Menu.objects.filter(pk__in=cart, tersedia=True)
               if 0 < cart[m.pk] <= 100]
    if not pilihan or not all(data.values()) or len(data['nama']) > 100 or len(data['whatsapp']) > 20:
        messages.error(request, 'Pesanan gagal. Periksa data dan keranjang Anda.')
        return redirect('index')
    with transaction.atomic():
        pesanan = Pesanan.objects.create(total=sum(m.harga * q for m, q in pilihan), **data)
        ItemPesanan.objects.bulk_create(
            ItemPesanan(pesanan=pesanan, nama_menu=m.nama, harga=m.harga, jumlah=q) for m, q in pilihan)
    return redirect('pembayaran', kode=pesanan.kode)


def pembayaran(request, kode):
    pesanan = get_object_or_404(Pesanan, kode=kode)
    qris_ada = bool(finders.find(QRIS))
    if request.method == 'POST' and pesanan.status == 'belum' and qris_ada:
        pesanan.status = 'menunggu'
        pesanan.save(update_fields=['status'])
        return redirect('pembayaran', kode=kode)
    return render(request, 'mahasiswa/pembayaran.html',
                  {'pesanan': pesanan, 'qris_ada': qris_ada, 'qris': QRIS})


@staff_member_required(login_url='seller_login')
def seller_dashboard(request):
    """Halaman khusus penjual; hanya akun staf/admin yang dapat membukanya."""
    return render(request, 'mahasiswa/seller_dashboard.html', {
        'menunggu': Pesanan.objects.filter(status='menunggu').count()})
