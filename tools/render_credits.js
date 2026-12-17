// Renders the default (Film) credits tab to static HTML, using the same data
// and template as the page script in index.html. Usage: node render_credits.js en|hu
const fs = require('fs'), path = require('path'), vm = require('vm');
const lang = process.argv[2] === 'hu' ? 'hu' : 'en';
const src = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const grab = (start, end) => { const i = src.indexOf(start); const j = src.indexOf(end, i); if (i < 0 || j < 0) throw new Error('not found: ' + start); return src.slice(i, j + end.length); };
const lists = grab('const lists=', ']]];');
const awards = grab('const awards={', '};');
const service = grab('const serviceTitles=', ');');
const creditList = grab('function creditList(i){', '\n}');
const showFn = grab('function show(i){', "join('')}");
const rowExpr = showFn.slice(showFn.indexOf('creditList(i).map('), showFn.lastIndexOf("join('')") + "join('')".length);
const code = `${lists}\n${awards}\n${service}\n${creditList}\nconst en=${lang === 'en'};\nconst i=0;\nout=${rowExpr};`;
const ctx = { out: '' };
vm.runInNewContext(code, ctx);
process.stdout.write(ctx.out);
