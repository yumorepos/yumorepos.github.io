(function () {
  'use strict';
  const yearEl = document.getElementById('year');
  if (yearEl) yearEl.textContent = new Date().getFullYear();
  const menuBtn = document.getElementById('mobile-menu-btn');
  const mobileMenu = document.getElementById('mobile-menu');
  if (!menuBtn || !mobileMenu) return;
  document.documentElement.classList.add('has-js');
  const closeMenu = () => {
    menuBtn.classList.remove('active');
    mobileMenu.classList.remove('active');
    menuBtn.setAttribute('aria-expanded', 'false');
  };
  menuBtn.addEventListener('click', () => {
    menuBtn.classList.toggle('active');
    mobileMenu.classList.toggle('active');
    menuBtn.setAttribute('aria-expanded', String(menuBtn.classList.contains('active')));
  });
  mobileMenu.querySelectorAll('a').forEach(link => link.addEventListener('click', closeMenu));
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && mobileMenu.classList.contains('active')) {
      closeMenu();
      menuBtn.focus();
    }
  });
})();
