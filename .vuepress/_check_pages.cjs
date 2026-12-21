const fs = require('fs'), path = require('path');
const { parse } = require('@vue/compiler-dom');

const root = path.join(process.cwd(), '.vuepress', '.temp', 'pages');
let bad = 0, total = 0;
function walk(dir) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p);
    else if (e.name.endsWith('.vue')) check(p);
  }
}
function check(file) {
  total++;
  const src = fs.readFileSync(file, 'utf8');
  const a = src.indexOf('<template>');
  const b = src.lastIndexOf('</template>');
  const tpl = a >= 0 && b > a ? src.slice(a + 10, b) : src;
  const errors = [];
  parse(tpl, { onError: (e) => errors.push(e.message + ' @' + e.loc.start.line) });
  if (errors.length) {
    bad++;
    console.log('FAIL', path.relative(root, file));
    errors.slice(0, 3).forEach((m) => console.log('   ', m));
  }
}
walk(root);
console.log(`parsed ${total} pages, ${bad} with template errors`);
