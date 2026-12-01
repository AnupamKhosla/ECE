(() => {
  // Photos in a figure that are not already a link can be enlarged in place (AGENTS.md: same-page enlargement).
  const zoomable = [...document.querySelectorAll('main figure img')].filter(img => !img.closest('a'));
  if (!document.querySelector('a[data-image-preview]') && !zoomable.length) return;
  const dialog = document.createElement('dialog');
  if (typeof dialog.showModal !== 'function') return;
  dialog.id = 'image-preview';
  dialog.className = 'image-preview';
  dialog.setAttribute('aria-labelledby', 'image-preview-title');
  dialog.innerHTML = `
    <div class="image-preview-header">
      <h2 id="image-preview-title">Image preview</h2>
      <form method="dialog"><button class="image-preview-close" autofocus>Close</button></form>
    </div>
    <img alt="" hidden referrerpolicy="no-referrer">
    <p class="image-preview-status" role="status" hidden></p>
    <p id="image-preview-note" hidden></p>
    <div class="image-preview-footer">
      <a class="image-preview-original" target="_blank" rel="noopener noreferrer">Open full-size image</a>
      <a class="image-preview-credit" target="_blank" rel="noopener noreferrer" hidden></a>
    </div>`;
  document.body.append(dialog);

  const title = dialog.querySelector('#image-preview-title');
  const image = dialog.querySelector('img');
  const note = dialog.querySelector('#image-preview-note');
  const status = dialog.querySelector('.image-preview-status');
  const original = dialog.querySelector('.image-preview-original');
  const credit = dialog.querySelector('.image-preview-credit');

  function show(o) {
    dialog.classList.toggle('image-preview-wide', !!o.wide);
    title.textContent = o.heading;
    image.alt = o.alt;
    note.textContent = o.note || '';
    note.hidden = !note.textContent;
    original.href = o.url;
    credit.hidden = !o.creditHref;
    if (o.creditHref) {
      credit.href = o.creditHref;
      credit.textContent = o.creditText;
    }
    image.hidden = true;
    status.hidden = false;
    status.textContent = 'Loading image…';
    o.focus.focus({ preventScroll: true });
    dialog.showModal();
    const url = o.url;
    image.src = url;
    image.decode().then(() => {
      if (image.src !== url) return;
      image.hidden = false;
      status.hidden = true;
    }, () => {
      if (image.src !== url) return;
      status.textContent = 'The image could not load. Open the image or source link below.';
    });
  }

  function showFigure(img) {
    const caption = img.closest('figure').querySelector('figcaption');
    const small = caption && caption.querySelector('small');
    const source = (small && small.querySelector('a')) || (caption && caption.querySelector('a'));
    let text = '';
    if (caption) {
      const copy = caption.cloneNode(true);
      copy.querySelectorAll('small').forEach(n => n.remove());
      text = copy.textContent.replace(/\s+/g, ' ').trim();
    }
    show({
      wide: true,
      heading: img.alt || 'Photo',
      alt: img.alt || '',
      note: text,
      url: img.currentSrc || img.src,
      creditHref: source ? source.href : '',
      creditText: small ? small.textContent.replace(/\s+/g, ' ').trim() : (source ? source.textContent : ''),
      focus: img
    });
  }

  zoomable.forEach(img => {
    img.classList.add('image-preview-zoomable');
    img.tabIndex = 0;
    img.setAttribute('role', 'button');
    img.setAttribute('aria-label', 'Enlarge photo: ' + (img.alt || 'photo'));
  });

  document.addEventListener('click', event => {
    if (event.defaultPrevented || event.button !== 0 ||
        event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const link = event.target.closest('a[data-image-preview]');
    if (link) {
      event.preventDefault();
      const source = document.getElementById(link.dataset.previewSource);
      show({
        heading: link.dataset.imagePreview,
        alt: link.querySelector('img')?.alt || link.dataset.previewAlt || link.dataset.imagePreview,
        note: link.dataset.previewNote,
        url: link.href,
        creditHref: source ? source.href : '',
        creditText: source ? source.textContent : '',
        focus: link
      });
      return;
    }
    const img = event.target.closest('img.image-preview-zoomable');
    if (img) showFigure(img);
  });

  document.addEventListener('keydown', event => {
    const img = event.target.closest && event.target.closest('img.image-preview-zoomable');
    if (!img || (event.key !== 'Enter' && event.key !== ' ')) return;
    event.preventDefault();
    showFigure(img);
  });

  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const bounds = dialog.getBoundingClientRect();
    if (event.clientX < bounds.left || event.clientX >= bounds.right ||
        event.clientY < bounds.top || event.clientY >= bounds.bottom) dialog.close();
  });
})();
