const fs = require('fs');
const f = process.argv[2];
const s = fs.readFileSync(f, 'utf8');
const m = s.match(/<script type="text\/x-dc" data-dc-script data-props='([^']*)'>([\s\S]*?)<\/script>/);
const props0 = JSON.parse(m[1]);
const props = {}; for (const k in props0) if (props0[k] && props0[k].default !== undefined) props[k] = props0[k].default;
Object.assign(props, JSON.parse(process.argv[3] || '{}'));
class DCLogic { constructor(p) { this.props = p; this.state = {}; } setState(o) { Object.assign(this.state, typeof o === 'function' ? o(this.state) : o); } }
const C = new Function('DCLogic', m[2] + '\nreturn Component;')(DCLogic);
const c = new C(props);
const holes = [...new Set([...s.replace(m[0], '').matchAll(/\{\{\s*([\w.]+)\s*\}\}/g)].map(x => x[1]))];
const run = (label) => {
  const v = c.renderVals();
  const loopVars = new Set([...s.matchAll(/as="(\w+)"/g)].map(x => x[1]));
  const missing = holes.filter(h => { const [root] = h.split('.'); if (loopVars.has(root) || ['true','false'].includes(root)) return false; let o = v; for (const p of h.split('.')) { if (o == null || !(p in Object(o))) return true; o = o[p]; } return false; });
  console.log(label, 'missing:', missing.join(',') || 'none');
  return v;
};
let v = run('init');
const acts = JSON.parse(process.argv[4] || '[]');
for (const a of acts) { let fn = v; for (const p of a.split('.')) fn = /^\d+$/.test(p) ? fn[+p] : fn[p]; fn(); v = run(a); }
console.log(JSON.stringify(Object.fromEntries(Object.entries(v).filter(([k, x]) => typeof x !== 'function' && typeof x !== 'object'))).slice(0, 600));
if (v.dr) console.log('drawer', v.dr.name, v.dr.sub, v.dr.price, v.dr.subtotal, v.dr.addons.map(a => a.name + ':' + a.label).join('|'));
