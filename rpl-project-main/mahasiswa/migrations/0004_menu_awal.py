from django.db import migrations


def isi(apps, schema_editor):
    Menu = apps.get_model('mahasiswa', 'Menu')
    for nama, harga, foto, ket in [
        ('Pizza Supreme', 45000, 'pizza-hero.webp', 'Perpaduan topping melimpah dengan paprika, jamur, dan keju.'),
        ('Pizza Classic', 40000, 'pizza-varian-1.jpeg', 'Pizza gurih dengan saus spesial dan topping pilihan.'),
        ('Pizza Cheese Melt', 48000, 'pizza-varian-2.webp', 'Keju melimpah dan tekstur lembut untuk pencinta keju.'),
    ]:
        Menu.objects.create(nama=nama, harga=harga, deskripsi=ket, gambar_statis='mahasiswa/img/' + foto)


class Migration(migrations.Migration):
    dependencies = [('mahasiswa', '0003_menu_pesanan')]
    operations = [migrations.RunPython(isi, migrations.RunPython.noop)]
