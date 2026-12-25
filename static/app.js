(() => {
  'use strict';

  // Synchronise l'état visuel des ambiances avec le choix radio réel.
  const themeOptions = [...document.querySelectorAll('.theme-option')];
  const syncThemes = () => themeOptions.forEach((option) => {
    const input = option.querySelector('input[type="radio"]');
    option.classList.toggle('selected', Boolean(input && input.checked));
  });
  themeOptions.forEach((option) => option.addEventListener('change', syncThemes));
  syncThemes();

  // Retour visuel discret après copie d'une proposition.
  document.querySelectorAll('[data-copy]').forEach((button) => {
    button.addEventListener('click', async () => {
      const value = button.dataset.copy || '';
      const label = button.querySelector('span');
      const original = label ? label.textContent : '';
      try {
        if (navigator.clipboard && window.isSecureContext) {
          await navigator.clipboard.writeText(value);
        } else {
          const helper = document.createElement('textarea');
          helper.value = value;
          helper.setAttribute('readonly', '');
          helper.style.position = 'fixed';
          helper.style.opacity = '0';
          document.body.appendChild(helper);
          helper.select();
          const copied = document.execCommand('copy');
          helper.remove();
          if (!copied) throw new Error('Copy unavailable');
        }
        button.classList.add('copied');
        if (label) label.textContent = 'Copié';
      } catch (_) {
        if (label) label.textContent = 'Copie impossible';
      }
      window.setTimeout(() => {
        button.classList.remove('copied');
        if (label) label.textContent = original;
      }, 1500);
    });
  });

  // Filtrage instantané des cartes de l'historique.
  const search = document.getElementById('history-search');
  const cards = [...document.querySelectorAll('.history-card')];
  const emptySearch = document.getElementById('no-search-results');
  if (search) {
    search.addEventListener('input', () => {
      const query = search.value.trim().toLocaleLowerCase('fr');
      let visible = 0;
      cards.forEach((card) => {
        const matches = (card.dataset.search || '').includes(query);
        card.hidden = !matches;
        if (matches) visible += 1;
      });
      if (emptySearch) emptySearch.hidden = visible > 0;
    });
  }

  // Évite les doubles soumissions et conserve la validation native du navigateur.
  document.querySelectorAll('#surname-form, #record-form, .auth-form').forEach((form) => {
    form.addEventListener('submit', (event) => {
      if (!form.reportValidity()) {
        event.preventDefault();
        return;
      }
      const button = form.querySelector('button[type="submit"]');
      if (!button || button.dataset.submitted === 'true') {
        event.preventDefault();
        return;
      }
      button.dataset.submitted = 'true';
      button.classList.add('is-loading');
      button.setAttribute('aria-busy', 'true');
      button.disabled = true;
      const label = button.querySelector('span:first-child');
      if (label && form.id === 'surname-form') label.textContent = 'Génération en cours…';
    });
  });

  // Entrée progressive des blocs, désactivée si l'utilisateur préfère moins d'animations.
  if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const candidates = document.querySelectorAll('.landing-copy, .landing-art, .generator-panel, .results-page, .history-page, .auth-card, .auth-aside');
    candidates.forEach((element) => element.classList.add('reveal-ready'));
    requestAnimationFrame(() => candidates.forEach((element, index) => {
      window.setTimeout(() => element.classList.add('revealed'), Math.min(index * 70, 210));
    }));
  }
})();
