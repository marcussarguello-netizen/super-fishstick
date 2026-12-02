const fs=require('fs');const f=process.argv[2];const s=fs.readFileSync(f,'utf8');
const m=s.match(/data-dc-script data-props='([^']*)'>([\s\S]*?)<\/script>/);
class DCLogic{constructor(p){this.props=p;this.state={};}setState(o){Object.assign(this.state,o);}}
const C=new Function('DCLogic',m[2]+'\nreturn Component;')(DCLogic);const c=new C({});
let v=c.renderVals(); eval(process.argv[3]); 
