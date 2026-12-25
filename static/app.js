(() => {
  'use strict';

  // Sélection des thèmes : carte entière cliquable et état visuel synchronisé.
  document.querySelectorAll('.theme-option input[type="radio"]').forEach((input) => {
    input.addEventListener('change', () => {
      document.querySelectorAll('.theme-option').forEach((card) => card.classList.remove('selected'));
      input.closest('.theme-option')?.classList.add('selected');
    });
  });

  // État de chargement lors de la génération ou de l'enregistrement.
  document.querySelectorAll('#surname-form, #record-form').forEach((form) => {
    form.addEventListener('submit', (event) => {
      if (!form.reportValidity()) {
        event.preventDefault();
        return;
      }
      const button = form.querySelector('button[type="submit"]');
      if (button) {
        button.classList.add('is-loading');
        button.disabled = true;
        button.setAttribute('aria-busy', 'true');
        const label = button.querySelector('span:nth-child(2)') || button.querySelector('span:first-child');
        if (label && form.id === 'surname-form') label.textContent = 'Création en cours…';
      }
    });
  });

  // Copie d'un surnom sans dépendance externe.
  document.querySelectorAll('[data-copy]').forEach((button) => {
    button.addEventListener('click', async (event) => {
      event.preventDefault();
      event.stopPropagation();
      const value = button.dataset.copy || '';
      try {
        await navigator.clipboard.writeText(value);
        button.classList.add('copied');
        const label = button.querySelector('span');
        if (label) label.textContent = 'Copié';
        window.setTimeout(() => {
          button.classList.remove('copied');
          if (label) label.textContent = 'Copier';
        }, 1500);
      } catch (_) {
        const field = document.createElement('textarea');
        field.value = value;
        field.setAttribute('readonly', '');
        field.style.position = 'fixed';
        field.style.opacity = '0';
        document.body.appendChild(field);
        field.select();
        try { document.execCommand('copy'); } finally { field.remove(); }
      }
    });
  });

  // Recherche instantanée dans le carnet, sans requête serveur.
  const search = document.getElementById('history-search');
  const cards = Array.from(document.querySelectorAll('.history-card'));
  const emptySearch = document.getElementById('no-search-results');
  if (search && cards.length) {
    search.addEventListener('input', () => {
      const query = search.value.trim().toLocaleLowerCase('fr');
      let visible = 0;
      cards.forEach((card) => {
        const match = (card.dataset.search || '').includes(query);
        card.hidden = !match;
        if (match) visible += 1;
      });
      if (emptySearch) emptySearch.hidden = visible !== 0;
    });
  }
})();
