(() => {
  // Photos in a figure that are not already a link can be enlarged in place (AGENTS.md: same-page enlargement).
  const zoomable = [...document.querySelectorAll('main figure img')].filter(img => !img.closest('a'));
  // Static drawings in figures too, on screens wide enough for the dialog to show them larger. Drawings inside
  // widgets or photo annotations, nested drawings and drawings a page script updates are left alone.
  const code = [...document.scripts].filter(s => !s.src).map(s => s.textContent).join(' ');
  const scripted = svg => [svg, ...svg.querySelectorAll('[id]')].some(n => n.id &&
    (code.includes("'" + n.id + "'") || code.includes('"' + n.id + '"')));
  const drawings = window.matchMedia('(min-width: 601px)').matches
    ? [...document.querySelectorAll('main figure svg[viewBox]')].filter(svg =>
        !svg.parentNode.closest('svg') && !svg.closest('.widget, .photo-annotation, a') && !scripted(svg))
    : [];
  if (!document.querySelector('a[data-image-preview]') && !zoomable.length && !drawings.length) return;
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
    <div class="image-preview-drawing" hidden></div>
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
  const drawingBox = dialog.querySelector('.image-preview-drawing');

  dialog.addEventListener('close', () => {
    if (dialog.open) return; // the close event is queued; a preview opened since then must stay
    drawingBox.replaceChildren();
    drawingBox.hidden = true;
    original.hidden = false;
  });

  function captionOf(fig) {
    const caption = fig && fig.querySelector('figcaption');
    const small = caption && caption.querySelector('small');
    const source = (small && small.querySelector('a')) || (caption && caption.querySelector('a'));
    let text = '';
    if (caption) {
      const copy = caption.cloneNode(true);
      copy.querySelectorAll('small').forEach(n => n.remove());
      text = copy.textContent.replace(/\s+/g, ' ').trim();
    }
    return {
      text,
      creditHref: source ? source.href : '',
      creditText: small ? small.textContent.replace(/\s+/g, ' ').trim() : (source ? source.textContent : '')
    };
  }

  function showDrawing(svg) {
    const cap = captionOf(svg.closest('figure'));
    const label = (svg.getAttribute('aria-label') || '').replace(/^Enlarge drawing: /, '') || cap.text || 'Drawing';
    const copy = svg.cloneNode(true);
    [copy, ...copy.querySelectorAll('[id]')].forEach(n => n.removeAttribute('id'));
    copy.removeAttribute('tabindex');
    copy.removeAttribute('aria-labelledby');
    copy.removeAttribute('aria-describedby');
    copy.setAttribute('role', 'img');
    copy.setAttribute('aria-label', label);
    copy.classList.remove('image-preview-zoomable');
    dialog.classList.add('image-preview-wide');
    // "Figure 3. Two sources feed node A. The current…" → "Figure 3. Two sources feed node A."
    const firstSentence = (cap.text.match(/^(Figure\s+[\w.-]+?\.\s+)?.*?\.(?=\s|$)/) || [''])[0].trim();
    title.textContent = label.length <= 90 ? label
      : (firstSentence && firstSentence.length <= 90 ? firstSentence : 'Drawing');
    note.textContent = cap.text;
    note.hidden = !note.textContent;
    image.hidden = true;
    status.hidden = true;
    original.hidden = true;
    credit.hidden = !cap.creditHref;
    if (cap.creditHref) {
      credit.href = cap.creditHref;
      credit.textContent = cap.creditText;
    }
    drawingBox.replaceChildren(copy);
    drawingBox.hidden = false;
    svg.focus({ preventScroll: true });
    dialog.showModal();
  }

  function show(o) {
    drawingBox.replaceChildren();
    drawingBox.hidden = true;
    original.hidden = false;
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
    const cap = captionOf(img.closest('figure'));
    show({
      wide: true,
      heading: img.alt || 'Photo',
      alt: img.alt || '',
      note: cap.text,
      url: img.currentSrc || img.src,
      creditHref: cap.creditHref,
      creditText: cap.creditText,
      focus: img
    });
  }

  zoomable.forEach(img => {
    img.classList.add('image-preview-zoomable');
    img.tabIndex = 0;
    img.setAttribute('role', 'button');
    img.setAttribute('aria-label', 'Enlarge photo: ' + (img.alt || 'photo'));
  });

  drawings.forEach(svg => {
    svg.classList.add('image-preview-zoomable');
    svg.setAttribute('tabindex', '0');
    const cap = captionOf(svg.closest('figure'));
    const label = svg.getAttribute('aria-label') || cap.text || 'drawing';
    svg.setAttribute('role', 'button');
    svg.setAttribute('aria-label', 'Enlarge drawing: ' + label);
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
    if (img) { showFigure(img); return; }
    const svg = !dialog.contains(event.target) && event.target.closest('svg.image-preview-zoomable');
    if (svg) showDrawing(svg);
  });

  document.addEventListener('keydown', event => {
    if (event.key !== 'Enter' && event.key !== ' ') return;
    const el = event.target.closest && event.target.closest('.image-preview-zoomable');
    if (!el || dialog.contains(el)) return;
    event.preventDefault();
    if (el.tagName.toLowerCase() === 'img') showFigure(el); else showDrawing(el);
  });

  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const bounds = dialog.getBoundingClientRect();
    if (event.clientX < bounds.left || event.clientX >= bounds.right ||
        event.clientY < bounds.top || event.clientY >= bounds.bottom) dialog.close();
  });
})();
