// Set each chapter page's book label from the catalogue (tutorial/assets/toc.js): the breadcrumb line, the eyebrow
// above the title and the body's book class. Run after moving a chapter between books or parts:
//   node scripts/sync-chapter-labels.mjs          (writes the pages)
//   node scripts/sync-chapter-labels.mjs --check  (lists pages that differ; exit code 1 if any)
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { runInNewContext } from 'node:vm';

const tutorial = new URL('../tutorial/', import.meta.url);
const window = {};
runInNewContext(readFileSync(new URL('assets/toc.js', tutorial), 'utf8'), { window });
const checkOnly = process.argv.includes('--check');

export function labelled(html, book, part, chapter) {
  return html
    .replace(/<body class="book-[a-z]+"/, `<body class="book-${book.id}"`)
    .replace(/<div class="crumbs">[\s\S]*?<\/div>/, `<div class="crumbs"><a href="../index.html">ECE Workbench</a> › ${book.title} › ${part.title}</div>`)
    .replace(/<span class="eyebrow">[^<]*<\/span>/, `<span class="eyebrow">${book.short} · ${chapter.n}</span>`);
}

const differ = [];
for (const book of window.TOC.books) {
  for (const part of book.parts) {
    for (const chapter of part.chapters) {
      const file = new URL(chapter.file, tutorial);
      if (!existsSync(file)) continue;
      const html = readFileSync(file, 'utf8');
      const next = labelled(html, book, part, chapter);
      if (next === html) continue;
      differ.push(chapter.n);
      if (!checkOnly) writeFileSync(file, next);
    }
  }
}
console.log(checkOnly ? `pages whose labels differ from the catalogue: ${differ.length}` : `pages relabelled: ${differ.length}`);
if (differ.length) console.log(differ.join(' '));
if (checkOnly && differ.length) process.exit(1);
