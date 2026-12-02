const fs=require('fs');
const f=process.argv[2], out=process.argv[3];
const props=process.argv[4]||'{}';
const s=fs.readFileSync(f,'utf8');
const sm=s.match(/<script type="text\/x-dc" data-dc-script data-props='([^']*)'>([\s\S]*?)<\/script>/);
const body=s.replace(sm[0],'');
const helm=(body.match(/<helmet>([\s\S]*?)<\/helmet>/)||[,''])[1];
const markup=body.match(/<x-dc>([\s\S]*?)<\/x-dc>/)[1].replace(/<helmet>[\s\S]*?<\/helmet>/,'');
const html=`<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{font-family:Inter,Arial,sans-serif}</style>${helm.replace(/<link[^>]*>/g,'')}</head><body><div id="root"></div>
<script>
const MARK=${JSON.stringify(markup)}; const P0=${sm[1]}; const OVER=${props};
class DCLogic{constructor(p){this.props=p;this.state={}}setState(o){Object.assign(this.state,typeof o==='function'?o(this.state):o)}}
${sm[2]}
const props={};for(const k in P0)if(P0[k]&&P0[k].default!==undefined)props[k]=P0[k].default;Object.assign(props,OVER);
const c=new Component(props);const vals=c.renderVals();
function get(p,sc){const parts=p.split('.');let o=sc[parts[0]]!==undefined?sc[parts[0]]:vals[parts[0]];for(let i=1;i<parts.length;i++){if(o==null)return undefined;o=o[parts[i]]}return o}
function sub(str,sc){return str.replace(/\\{\\{\\s*([\\w.]+)\\s*\\}\\}/g,(m,p)=>{const v=get(p,sc);return typeof v==='function'||v==null?'':String(v)})}
function expand(node,sc,parent){
  for(const ch of [...node.childNodes]){
    if(ch.nodeType===3){parent.appendChild(document.createTextNode(sub(ch.textContent,sc)));continue}
    if(ch.nodeType!==1)continue;
    const tn=ch.tagName.toLowerCase();
    if(tn==='sc-for'){const list=get(ch.getAttribute('list').replace(/[{}\\s]/g,''),sc)||[];const as=ch.getAttribute('as');list.forEach((it,i)=>expand(ch,Object.assign({},sc,{[as]:it}),parent));continue}
    if(tn==='sc-if'){const v=get(ch.getAttribute('value').replace(/[{}\\s]/g,''),sc);if(v)expand(ch,sc,parent);continue}
    const NS=(tn==='svg'||(parent.namespaceURI==='http://www.w3.org/2000/svg'&&parent.tagName.toLowerCase()!=='foreignobject'))?'http://www.w3.org/2000/svg':null;const el=NS?document.createElementNS(NS,tn):document.createElement(tn);
    for(const a of ch.attributes){if(a.name.startsWith('hint-')||a.name.toLowerCase().startsWith('on'))continue;try{el.setAttribute(a.name,sub(a.value,sc))}catch(e){}}
    expand(ch,sc,el);parent.appendChild(el);
  }
}
const tpl=document.createElement('div');tpl.innerHTML=MARK;
expand(tpl,{},document.getElementById('root'));
document.querySelectorAll('img').forEach(i=>{if((i.getAttribute('src')||'').startsWith('/_blob')||!i.getAttribute('src'))i.src='data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300"><rect width="400" height="300" fill="%23d8d8de"/></svg>'});
window.onload=()=>{setTimeout(()=>{document.body.setAttribute('data-h',document.documentElement.scrollHeight)},50)};
</script></body></html>`;
fs.writeFileSync(out,html);
