import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, statSync } from 'node:fs';
import { runInNewContext } from 'node:vm';

const tutorial = new URL('../tutorial/', import.meta.url);
const window = {};
runInNewContext(readFileSync(new URL('assets/toc.js', tutorial), 'utf8'), { window });
const chapters = window.TOC.books.flatMap(book => book.parts.flatMap(part => part.chapters));

test('each published catalogue entry has its own chapter file', () => {
  const slugs = new Set();
  const files = new Set();

  for (const chapter of chapters) {
    assert.ok(!slugs.has(chapter.n), `Repeated chapter ID ${chapter.n}`);
    assert.ok(!files.has(chapter.file), `Repeated chapter path ${chapter.file}`);
    slugs.add(chapter.n);
    files.add(chapter.file);

    if (chapter.planned === true) continue;
    const file = statSync(new URL(chapter.file, tutorial), { throwIfNoEntry: false });
    assert.ok(file?.isFile() && file.size > 0, `${chapter.n} needs ${chapter.file}`);
  }
});

test('each published chapter has a local photograph and video reference', () => {
  const photoSource = /\bsrc=["'](\.\.\/assets\/(?:photos|bms)\/[^"']+\.(?:jpe?g|png|webp))["']/i;
  const altText = /\balt=["']([^"']+)["']/i;
  const illustration = /\b(?:diagram|schematic|3D viewer|screenshot)\b/i;
  const linkedVideo = /\b(?:href|src)=["']https?:\/\/(?:[\w.-]+\.)?(?:youtube(?:-nocookie)?\.com\/|youtu\.be\/|vimeo\.com\/)/i;
  const videoElement = /<video\b[^>]*\bsrc=["'][^"']+["']|<video\b[^>]*>\s*<source\b[^>]*\bsrc=["'][^"']+["']/i;
  const publisherVideo = /<p\b[^>]*class=["'][^"']*\bcourse-video\b[^"']*["'][^>]*>(?:(?!<\/p>)[\s\S])*?<a\b[^>]*href=["']https?:\/\/[^"']+["']/i;
  const gaps = [];

  for (const chapter of chapters.filter(chapter => chapter.planned !== true)) {
    const file = new URL(chapter.file, tutorial);
    const content = readFileSync(file, 'utf8');
    const hasPhoto = (content.match(/<img\b[^>]+>/gi) ?? []).some(image => {
      const source = photoSource.exec(image)?.[1];
      const description = altText.exec(image)?.[1];
      if (!source || !description || illustration.test(description)) return false;
      return statSync(new URL(source, file), { throwIfNoEntry: false })?.isFile();
    });

    if (!hasPhoto) gaps.push(`${chapter.n} needs a local photo with alt text`);
    if (!linkedVideo.test(content) && !videoElement.test(content) && !publisherVideo.test(content)) {
      gaps.push(`${chapter.n} needs a video reference`);
    }
  }

  assert.deepEqual(gaps, []);
});

test('each chapter page carries the book and part the catalogue gives it', () => {
  const drift = [];
  for (const book of window.TOC.books) {
    for (const part of book.parts) {
      for (const chapter of part.chapters) {
        if (chapter.planned === true) continue;
        const html = readFileSync(new URL(chapter.file, tutorial), 'utf8');
        if (html.includes('data-standalone-lesson')) continue; // keeps its own layout (T11+)
        const crumbs = `<div class="crumbs"><a href="../index.html">ECE Workbench</a> › ${book.title} › ${part.title}</div>`;
        if (!html.includes(crumbs) || !html.includes(`<body class="book-${book.id}"`)
            || !html.includes(`<span class="eyebrow">${book.short} · ${chapter.n}</span>`)) {
          drift.push(`${chapter.n}: run node scripts/sync-chapter-labels.mjs`);
        }
      }
    }
  }
  assert.deepEqual(drift, []);
});

test('every book has a group, a short name and at least one chapter', () => {
  for (const book of window.TOC.books) {
    assert.ok(book.group && book.short && book.title, `${book.id} needs group, short and title`);
    assert.ok(book.parts.some(part => part.chapters.length), `${book.id} has no chapters`);
  }
});

test('every part-card link opens a card that exists on the parts page', () => {
  const cards = new Set([...readFileSync(new URL('practice/p192-meet-the-parts-and-tools.html', tutorial), 'utf8')
    .matchAll(/<section class="part-card" id="part-([a-z0-9-]+)"/g)].map(m => m[1]));
  assert.ok(cards.size >= 30, 'the parts page should have its cards');
  let links = 0;
  for (const chapter of chapters) {
    if (chapter.planned === true) continue;
    const html = readFileSync(new URL(chapter.file, tutorial), 'utf8');
    for (const m of html.matchAll(/<a href="([^"]*)" data-part="([^"]+)">/g)) {
      assert.ok(cards.has(m[2]), `${chapter.n} links a missing card: ${m[2]}`);
      assert.ok(m[1].endsWith(`p192-meet-the-parts-and-tools.html#part-${m[2]}`), `${chapter.n}: ${m[2]} link points elsewhere`);
      links++;
    }
  }
  assert.ok(links > 200, `expected the Foundation's part links, found ${links}`);
});

test('every Foundation prerequisite comes earlier in the Foundation book', () => {
  const foundation = window.TOC.books.find(book => book.id === 'foundation');
  const order = foundation.parts.flatMap(part => part.chapters).filter(chapter => chapter.planned !== true);
  const position = new Map(order.map((chapter, index) => [chapter.file.split('/').pop(), index]));
  const byFile = new Map(chapters.map(chapter => [chapter.file.split('/').pop(), chapter.n]));
  const problems = [];

  order.forEach((chapter, index) => {
    const content = readFileSync(new URL(chapter.file, tutorial), 'utf8');
    for (const [, list] of content.matchAll(/<b>Before this<\/b>([\s\S]*?)<\/span>/g)) {
      for (const [, target] of list.matchAll(/href=["'](?:\.\.\/practice\/)?(p\d+-[\w-]+\.html)/g)) {
        if (!position.has(target)) problems.push(`${chapter.n} needs ${byFile.get(target) ?? target}, which is not in Foundation`);
        else if (position.get(target) > index) problems.push(`${chapter.n} needs ${byFile.get(target)}, which comes later`);
      }
    }
  });

  assert.deepEqual(problems, []);
});

test('no job-book lesson needs a later lesson in its book, or a lesson in another specialist book', () => {
  const jobBooks = window.TOC.books.filter(book => book.group === 'Job books');
  const byFile = new Map(chapters.map(chapter => [chapter.file.split('/').pop(), chapter.n]));
  const bookOf = new Map(jobBooks.flatMap(book => book.parts.flatMap(part => part.chapters).map(chapter => [chapter.file.split('/').pop(), book.id])));
  const problems = [];
  assert.ok(jobBooks.length >= 5);

  for (const book of jobBooks) {
    const order = book.parts.flatMap(part => part.chapters).filter(chapter => chapter.planned !== true);
    const position = new Map(order.map((chapter, index) => [chapter.file.split('/').pop(), index]));
    order.forEach((chapter, index) => {
      const content = readFileSync(new URL(chapter.file, tutorial), 'utf8');
      for (const [, list] of content.matchAll(/<b>Before this<\/b>([\s\S]*?)<\/span>/g)) {
        for (const [, target] of list.matchAll(/href=["'](?:\.\.\/\w+\/)?([pctwr]\d+-[\w-]+\.html)/g)) {
          if (position.get(target) > index) problems.push(`${book.id}: ${chapter.n} needs ${byFile.get(target)}, which comes later`);
          const other = bookOf.get(target);
          if (other && other !== book.id && other !== 'core') problems.push(`${book.id}: ${chapter.n} needs ${byFile.get(target)} from the ${other} book`);
        }
      }
    });
  }

  assert.deepEqual(problems, []);
});
