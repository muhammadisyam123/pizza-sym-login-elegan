// Hero carousel: tiap foto mendapat efek zoom perlahan dan berganti otomatis.
(() => {
  const slides = [...document.querySelectorAll('.hero-slide')];
  const dots = [...document.querySelectorAll('#slideDots button')];
  let current = 0;
  let timer;
  function showSlide(index) {
    if (!slides.length) return;
    current = index;
    slides.forEach((slide, i) => {
      slide.classList.toggle('active', i === current);
      const image = slide.querySelector('img');
      if (image) { image.style.animation = 'none'; void image.offsetWidth; image.style.animation = ''; }
    });
    dots.forEach((dot, i) => dot.classList.toggle('active', i === current));
  }
  function startSlides() {
    clearInterval(timer);
    timer = setInterval(() => showSlide((current + 1) % slides.length), 6500);
  }
  dots.forEach((dot, i) => dot.addEventListener('click', () => { showSlide(i); startSlides(); }));
  startSlides();

  const menuButton = document.getElementById('mobileMenu');
  const nav = document.getElementById('navLinks');
  menuButton?.addEventListener('click', () => nav.classList.toggle('open'));
  nav?.querySelectorAll('a').forEach(link => link.addEventListener('click', () => nav.classList.remove('open')));

  const cart = {};
  const rupiah = amount => new Intl.NumberFormat('id-ID', {style:'currency', currency:'IDR', maximumFractionDigits:0}).format(amount);
  const cartItems = document.getElementById('cartItems');
  const cartTotal = document.getElementById('cartTotal');
  const cartCount = document.getElementById('cartCount');
  const checkoutButton = document.getElementById('checkoutButton');
  function renderCart() {
    const entries = Object.values(cart);
    const count = entries.reduce((sum, item) => sum + item.qty, 0);
    const total = entries.reduce((sum, item) => sum + item.price * item.qty, 0);
    cartCount.textContent = count;
    cartTotal.textContent = rupiah(total);
    checkoutButton.disabled = count === 0;
    if (!entries.length) {
      cartItems.innerHTML = '<p class="empty-cart">Keranjangmu masih kosong. Yuk, pilih pizza favoritmu!</p>';
      return;
    }
    cartItems.innerHTML = entries.map(item => `
      <div class="cart-row">
        <div><strong>${item.name}</strong><small>${rupiah(item.price)} / pcs</small></div>
        <div class="quantity"><button type="button" data-action="minus" data-id="${item.id}" aria-label="Kurangi">−</button><b>${item.qty}</b><button type="button" data-action="plus" data-id="${item.id}" aria-label="Tambah">+</button></div>
        <strong>${rupiah(item.price * item.qty)}</strong>
      </div>`).join('');
  }
  document.querySelectorAll('.add-button').forEach(button => button.addEventListener('click', () => {
    const {id, name, price} = button.dataset;
    if (!cart[id]) cart[id] = {id, name, price:Number(price), qty:0};
    cart[id].qty++;
    renderCart();
    button.textContent = '✓ Ditambahkan';
    setTimeout(() => button.textContent = '+ Tambah ke keranjang', 1000);
  }));
  cartItems.addEventListener('click', event => {
    const button = event.target.closest('button[data-action]');
    if (!button) return;
    const item = cart[button.dataset.id];
    if (!item) return;
    item.qty += button.dataset.action === 'plus' ? 1 : -1;
    if (item.qty <= 0) delete cart[button.dataset.id];
    renderCart();
  });
  checkoutButton.addEventListener('click', () => {
    document.getElementById('checkoutPanel').hidden = false;
    document.getElementById('checkoutPanel').scrollIntoView({behavior:'smooth', block:'center'});
  });
  document.getElementById('checkoutForm').addEventListener('submit', event => {
    const entries = Object.values(cart);
    if (!entries.length) { event.preventDefault(); return; }
    document.getElementById('cartData').value = JSON.stringify(Object.fromEntries(entries.map(item => [item.id, item.qty])));
  });
  renderCart();
})();
