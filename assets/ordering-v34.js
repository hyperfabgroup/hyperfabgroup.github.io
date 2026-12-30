(() => {
  const filters = document.querySelector('.filters34');
  if (filters) {
    const cards = document.querySelectorAll('.directory33 a');
    filters.hidden = false;
    filters.addEventListener('click', event => {
      const tab = event.target.closest('[data-group]');
      if (!tab) return;
      for (const other of filters.children) other.setAttribute('aria-pressed', String(tab === other));
      for (const card of cards) card.hidden = tab.dataset.group !== 'all' && tab.dataset.group !== card.dataset.category;
    });
  }
  const button = document.querySelector('.brief34 button');
  if (!button) return;
  const label = button.textContent;
  button.hidden = false;
  button.addEventListener('click', async () => {
    const example = document.getElementById('example34');
    try {
      await navigator.clipboard.writeText(example.textContent);
      button.textContent = button.dataset.done;
      setTimeout(() => button.textContent = label, 2200);
    } catch {
      const range = document.createRange();
      range.selectNodeContents(example);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      button.textContent = document.documentElement.lang.startsWith('ar') ? 'انسخ النص المحدد' :
        document.documentElement.lang === 'fa' ? 'متن انتخاب‌شده را کپی کنید' : 'Copy the selected text';
    }
  });
})();
