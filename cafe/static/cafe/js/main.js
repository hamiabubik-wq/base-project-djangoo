const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];

const burger = $('.burger');
const navLinks = $('.nav__links');
if (burger && navLinks) {
  burger.addEventListener('click', () => navLinks.classList.toggle('open'));
  $$('.nav__links a').forEach(link => link.addEventListener('click', () => navLinks.classList.remove('open')));
}

const localFilterButtons = $$('[data-category]');
if (localFilterButtons.length) {
  localFilterButtons.forEach(button => {
    button.addEventListener('click', () => {
      localFilterButtons.forEach(btn => btn.classList.remove('active'));
      button.classList.add('active');
      const category = button.dataset.category;
      $$('.dish-card[data-category]').forEach(card => {
        card.style.display = category === 'all' || card.dataset.category === category ? '' : 'none';
      });
    });
  });
}

const apiGrid = $('#apiMenuGrid');
const apiButtons = $$('[data-api-category]');
const searchInput = $('#menuSearch');
let activeCategory = 'all';

function dishTemplate(item, index) {
  return `
    <article class="dish-card" data-category="${item.category_slug}">
      <div class="dish-card__img gradient-${(index % 6) + 1}">
        <span>${item.category === 'Кофе' ? '☕' : item.category === 'Выпечка' ? '🥐' : '🍽️'}</span>
        <button aria-label="Добавить в избранное">♡</button>
      </div>
      <div class="dish-card__body">
        <h3>${item.title}</h3>
        <p>${item.description || 'Фирменное блюдо Base CafeBakery.'}</p>
        <div><small>${item.weight || ''}</small><b>${item.price} ₽</b></div>
      </div>
    </article>`;
}

async function loadMenu() {
  if (!apiGrid) return;
  const params = new URLSearchParams();
  params.set('category', activeCategory);
  if (searchInput && searchInput.value.trim()) params.set('q', searchInput.value.trim());
  apiGrid.innerHTML = '<p>Загрузка меню...</p>';
  const response = await fetch(`/api/menu/?${params}`);
  const data = await response.json();
  apiGrid.innerHTML = data.items.length ? data.items.map(dishTemplate).join('') : '<p>Ничего не найдено.</p>';
}

if (apiGrid) {
  apiButtons.forEach(button => button.addEventListener('click', () => {
    apiButtons.forEach(btn => btn.classList.remove('active'));
    button.classList.add('active');
    activeCategory = button.dataset.apiCategory;
    loadMenu();
  }));
  if (searchInput) searchInput.addEventListener('input', () => loadMenu());
  loadMenu();
}

const homeMenuSearch = $('#homeMenuSearch');
if (homeMenuSearch) {
  homeMenuSearch.addEventListener('input', () => {
    const value = homeMenuSearch.value.toLowerCase().trim();
    $$('#dishGrid .dish-card').forEach(card => {
      const text = card.textContent.toLowerCase();
      card.classList.toggle('hidden', !text.includes(value));
    });
  });
}

function getCsrfToken(form) {
  return form.querySelector('[name=csrfmiddlewaretoken]')?.value || '';
}

const leadForm = $('#leadForm');
const leadStatus = $('#leadStatus');
if (leadForm) {
  leadForm.addEventListener('submit', async event => {
    event.preventDefault();
    const formData = new FormData(leadForm);
    const payload = Object.fromEntries(formData.entries());
    const submitButton = leadForm.querySelector('button[type="submit"]');

    if (leadStatus) leadStatus.textContent = 'Отправляем...';
    if (submitButton) submitButton.disabled = true;

    try {
      const response = await fetch(leadForm.dataset.leadUrl, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': getCsrfToken(leadForm),
        },
        body: JSON.stringify(payload),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || 'Не удалось отправить заявку.');
      leadForm.reset();
      if (leadStatus) leadStatus.textContent = data.message || 'Заявка сохранена.';
    } catch (error) {
      if (leadStatus) leadStatus.textContent = error.message;
    } finally {
      if (submitButton) submitButton.disabled = false;
    }
  });
}

const galleryItems = $$('.gallery-item');
const galleryModal = $('#galleryModal');
const galleryModalImg = $('#galleryModalImg');
const galleryModalTitle = $('#galleryModalTitle');
const galleryClose = $('#galleryClose');

if (galleryModal && galleryModalImg && galleryModalTitle) {
  galleryItems.forEach(item => {
    item.addEventListener('click', () => {
      galleryModalImg.src = item.dataset.image;
      galleryModalImg.alt = item.dataset.title;
      galleryModalTitle.textContent = item.dataset.title;
      galleryModal.classList.add('active');
      document.body.style.overflow = 'hidden';
    });
  });
}

function closeGallery() {
  if (!galleryModal) return;
  galleryModal.classList.remove('active');
  document.body.style.overflow = '';
}

if (galleryClose) galleryClose.addEventListener('click', closeGallery);
if (galleryModal) {
  galleryModal.addEventListener('click', event => {
    if (event.target === galleryModal) closeGallery();
  });
}
