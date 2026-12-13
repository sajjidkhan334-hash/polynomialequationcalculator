#!/usr/bin/env python3
import os, json, hashlib, re
ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,"output")
os.makedirs(OUT,exist_ok=True)
HOST="polynomialequationcalculator.pages.dev"; BASE=f"https://{HOST}"
KEY=hashlib.md5(b"polynomialequationcalculator-indexnow-2026").hexdigest()
TITLE="Polynomial Equation Calculator: Roots and Graph, Free"
DESC="Polynomial equation calculator: type x^2-5x+6=0 or enter coefficients to get all real and complex roots, factored form, steps and a graph. Free."
assert len(TITLE)<=60 and 141<=len(DESC)<=155,(len(TITLE),len(DESC))
FAQS=[
("How do I solve a polynomial equation?","Type the equation, like x^3-6x^2+11x-6=0, or pick a degree and enter the coefficients. The calculator finds every root, real and complex, and shows the factored form and graph."),
("What is a root of a polynomial?","A root is a value of x that makes the polynomial equal zero. On the graph, real roots are where the curve crosses or touches the x-axis."),
("Why do complex roots come in pairs?","With real coefficients, if a+bi is a root then a-bi is also a root. That is why a cubic always has at least one real root, and a quadratic with a negative discriminant has two complex roots."),
("What does the discriminant tell me?","For ax^2+bx+c=0, the discriminant is b^2-4ac. Positive means two real roots, zero means one repeated root, and negative means two complex roots."),
("Can every polynomial be factored by hand?","No. Degree 5 and higher has no general formula with roots and powers. This calculator still finds those roots numerically, so you get accurate decimal answers."),
]
schema={"@context":"https://schema.org","@graph":[
{"@type":"WebSite","name":"Polynomial Equation Calculator","url":BASE+"/"},
{"@type":"Organization","name":"Polynomial Equation Calculator","url":BASE+"/"},
{"@type":"WebPage","name":TITLE,"url":BASE+"/","description":DESC},
{"@type":"WebApplication","name":"Polynomial Equation Calculator","url":BASE+"/","applicationCategory":"EducationalApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"}},
{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"}]},
{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n} for i,n in enumerate(["Quadratic equations","Cubic equations","Quartic equations","Quintic equations","Real roots","Complex roots","Factored form","Graph"])]},
{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQS]}]}
CSS="""
*{box-sizing:border-box}body{margin:0;font-family:Georgia,'Times New Roman',serif;color:#1c2733;background:#ffffff;line-height:1.6}
header{background:#ffffff;color:#1c2733;padding:14px 20px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;border-bottom:3px solid #2563eb}
.logo{font-weight:700;font-size:20px;display:flex;align-items:center;gap:10px}.logo svg{flex:none}
nav a{color:#1d4ed8;text-decoration:none;margin-left:16px;font-size:15px}
.wrap{max-width:1060px;margin:0 auto;padding:26px 18px 50px}
h1{font-size:37px;margin:8px 0 4px;color:#111827;text-align:center}
.sub{text-align:center;color:#4b5563;max-width:680px;margin:0 auto 8px}
.board{background:#ffffff;background-image:linear-gradient(#eef2f7 1px,transparent 1px),linear-gradient(90deg,#eef2f7 1px,transparent 1px);background-size:26px 26px;border:2px solid #c7d2e0;border-radius:10px;padding:22px;margin:20px 0;box-shadow:0 4px 18px rgba(17,24,39,.07);color:#1c2733}
.eqrow{display:flex;gap:10px;flex-wrap:wrap}
.eqrow input[type=text]{flex:1;min-width:240px;font-family:'Courier New',monospace;font-size:19px;padding:13px 14px;border:2px dashed #2563eb;border-radius:6px;background:#ffffff;color:#111827}
button{font-family:inherit;cursor:pointer}
.solve{background:#2563eb;border:0;color:#ffffff;font-weight:700;font-size:17px;padding:13px 30px;border-radius:6px}
.presets{margin:14px 0 4px;color:#374151}.preset{background:#ffffff;border:1px solid #93b4e8;color:#1d4ed8;border-radius:999px;padding:6px 14px;margin:3px;font-family:'Courier New',monospace;font-size:13px}
.deg{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:16px 0 8px;color:#374151}
.deg button{background:#ffffff;border:1px solid #93b4e8;color:#1d4ed8;border-radius:6px;padding:8px 16px;font-size:15px}
.deg button.on{background:#2563eb;color:#ffffff;font-weight:700;border-color:#2563eb}
.coeffs{display:flex;gap:8px;flex-wrap:wrap;align-items:flex-end}
.coeffs label{font-family:'Courier New',monospace;font-size:13px;color:#4b5563;text-align:center}
.coeffs input{width:76px;display:block;margin-top:4px;font-family:'Courier New',monospace;font-size:17px;padding:9px 6px;text-align:center;border:1px solid #93b4e8;border-radius:6px;background:#ffffff;color:#111827}
.err{color:#b91c1c;font-weight:700;min-height:24px;margin-top:8px}
.results{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:20px 0}
.panel{background:#f8fafc;color:#1c2733;border:1px solid #dbe3ee;border-radius:10px;padding:20px 22px}
.panel h2{margin-top:0;color:#111827}
.roots{font-family:'Courier New',monospace;font-size:19px;line-height:1.9}
.roots b{color:#b45309}
.fact{font-family:'Courier New',monospace;font-size:16px;background:#eff6ff;border:1px solid #bfdbfe;border-radius:6px;padding:10px 12px;word-break:break-word;color:#1e3a5f}
.props{font-size:15px}.props td{border-bottom:1px solid #dbe3ee;padding:6px 8px}
.panel table{background:#ffffff;color:#1c2733}
.panel th{background:#1e40af;color:#ffffff}
.panel td{color:#1c2733;border-color:#dbe3ee}
canvas{width:100%;height:auto;background:#ffffff;border:1px solid #c7d2e0;border-radius:6px}
.steps{font-family:'Courier New',monospace;font-size:15px;line-height:1.9;white-space:pre-wrap}
.btns button{background:#1e40af;border:0;color:#ffffff;border-radius:6px;padding:10px 20px;font-weight:700;margin:4px 4px 0 0}
.evalrow{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:12px}
.evalrow input{width:90px;font-family:'Courier New',monospace;font-size:16px;padding:8px;border:1px solid #93b4e8;border-radius:6px;background:#ffffff;color:#111827}
h2{color:#111827;margin-top:36px}
table{width:100%;border-collapse:collapse;margin:12px 0;background:#ffffff;color:#1c2733}
th,td{border:1px solid #c7d2e0;padding:9px 11px;text-align:left;font-size:15px}
td{color:#1c2733}
tr:nth-child(even) td{background:#f8fafc}
th{background:#1e40af;color:#ffffff}
details{background:#f8fafc;color:#1c2733;border:1px solid #dbe3ee;border-radius:8px;padding:13px 16px;margin:10px 0}
summary{font-weight:700;cursor:pointer;color:#111827}
a{color:#1d4ed8}
footer{background:#f8fafc;color:#4b5563;text-align:center;padding:22px 14px;font-size:14px;border-top:3px solid #2563eb}
footer a{color:#1d4ed8;margin:0 8px}
@media(max-width:760px){.results{grid-template-columns:1fr}h1{font-size:28px}}
"""
JS=r"""
const $=id=>document.getElementById(id);
let coeffs=[1,-5,6], degree=2;
const sup={'0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹','-':'⁻'};
const supN=n=>String(n).split('').map(c=>sup[c]||c).join('');
function fmt(v){if(!isFinite(v))return '∞';let r=Math.round(v*1e6)/1e6;if(Math.abs(r)<1e-9)r=0;return String(r)}
function fmtC(z){let re=Math.round(z[0]*1e6)/1e6,im=Math.round(z[1]*1e6)/1e6;if(Math.abs(re)<1e-9)re=0;if(Math.abs(im)<1e-9)im=0;
 if(im===0)return fmt(re); if(re===0)return fmt(im)+'i'; return fmt(re)+(im>0?' + ':' - ')+fmt(Math.abs(im))+'i'}
function polyStr(c){let n=c.length-1,parts=[];
 for(let i=0;i<c.length;i++){let p=n-i,v=c[i];if(v===0)continue;
  let a=Math.abs(v),term=(p===0?fmt(a):(a===1?'':fmt(a))+'x'+(p>1?supN(p):''));
  parts.push((parts.length?(v<0?' - ':' + '):(v<0?'-':''))+term)}
 return parts.length?parts.join(''):'0'}
function trim(c){while(c.length>1&&Math.abs(c[0])<1e-12)c.shift();return c}
function parseSide(s){
 s=s.replace(/\s+/g,'').replace(/²/g,'^2').replace(/³/g,'^3').replace(/⁴/g,'^4').replace(/⁵/g,'^5').replace(/−/g,'-').replace(/\*/g,'');
 if(!s)return[0];
 if(s.includes('(')){
   let groups=[],rest=s;
   while(rest.includes('(')){let i=rest.indexOf('('),j=rest.indexOf(')',i);if(j<0)throw 'Check the brackets';
     groups.push(rest.slice(i+1,j));rest=rest.slice(0,i)+'@'+rest.slice(j+1)}
   let lead=rest.replace(/@/g,'').replace(/\^(\d+)/g,'');
   let mult=1;
   if(lead&&lead!=='-'&&lead!=='+'){let m=lead.match(/^[+-]?(\d*\.?\d+)(x)?$/);if(!m)throw 'Use a form like (x-2)(x-3)=0';mult=parseFloat(lead)||1;if(m[2])groups.push('x')}
   else if(lead==='-')mult=-1;
   let exps=[...s.matchAll(/\)\^(\d+)/g)].map(m=>+m[1]);
   let result=[mult];
   groups.forEach((g,gi)=>{let gc=parseSide(g),times=exps[gi]||1;
     for(let t=0;t<times;t++){let nr=new Array(result.length+gc.length-1).fill(0);
       result.forEach((a,i)=>gc.forEach((b,j)=>nr[i+j]+=a*b));result=nr}});
   return trim(result)}
 let terms=s.replace(/-/g,'+-').split('+').filter(t=>t!=='');
 let map={};
 for(let t of terms){let m=t.match(/^([+-]?\d*\.?\d*)x(?:\^(\d+))?$/),m2=t.match(/^[+-]?\d*\.?\d+$/);
  if(m){let v=(m[1]===''||m[1]==='+')?1:(m[1]==='-'?-1:parseFloat(m[1]));let p=m[2]?+m[2]:1;map[p]=(map[p]||0)+v}
  else if(m2){map[0]=(map[0]||0)+parseFloat(t)}
  else throw 'Could not read "'+t+'". Use x^2, 5x, numbers and brackets.'}
 let max=Math.max(...Object.keys(map).map(Number),0),c=[];
 for(let p=max;p>=0;p--)c.push(map[p]||0);
 return trim(c)}
function parseEq(s){
 let sides=s.split('=');if(sides.length>2)throw 'Use one equals sign';
 let L=parseSide(sides[0]),R=sides.length>1?parseSide(sides[1]):[0];
 let n=Math.max(L.length,R.length);
 L=[...Array(n-L.length).fill(0),...L];R=[...Array(n-R.length).fill(0),...R];
 return trim(L.map((v,i)=>v-R[i]))}
function solveRoots(c){
 let n=c.length-1;
 if(n<1)throw 'That is not an equation in x. Add an x term.';
 if(n===1)return[[-c[1]/c[0],0]];
 if(n===2){let[a,b,cc]=c,D=b*b-4*a*cc;
   if(D>=0){let s=Math.sqrt(D);return[[(-b+s)/(2*a),0],[(-b-s)/(2*a),0]]}
   let s=Math.sqrt(-D);return[[-b/(2*a),s/(2*a)],[-b/(2*a),-s/(2*a)]]}
 let a=c.map(v=>v/c[0]),roots=[];
 for(let i=0;i<n;i++){let ang=2*Math.PI*i/n+0.4;roots.push([Math.cos(ang)*1.3,Math.sin(ang)*1.3])}
 const mul=(p,q)=>[p[0]*q[0]-p[1]*q[1],p[0]*q[1]+p[1]*q[0]];
 const div=(p,q)=>{let d=q[0]*q[0]+q[1]*q[1];return[(p[0]*q[0]+p[1]*q[1])/d,(p[1]*q[0]-p[0]*q[1])/d]};
 function ev(z){let r=[a[0],0];for(let i=1;i<a.length;i++){r=mul(r,z);r[0]+=a[i]}return r}
 for(let it=0;it<300;it++){let maxd=0;
  for(let i=0;i<n;i++){let den=[1,0];
   for(let j=0;j<n;j++)if(j!==i){let d=[roots[i][0]-roots[j][0],roots[i][1]-roots[j][1]];if(Math.abs(d[0])<1e-12&&Math.abs(d[1])<1e-12)d[0]=1e-8;den=mul(den,d)}
   let delta=div(ev(roots[i]),den);roots[i]=[roots[i][0]-delta[0],roots[i][1]-delta[1]];
   maxd=Math.max(maxd,Math.abs(delta[0]),Math.abs(delta[1]))}
  if(maxd<1e-12)break}
 return roots.map(z=>[Math.abs(z[0])<1e-9?0:z[0],Math.abs(z[1])<1e-9?0:z[1]])}
function groupRoots(roots){
 let out=[];
 for(let r of roots){let g=out.find(g=>Math.abs(g.r[0]-r[0])<1e-5&&Math.abs(g.r[1]-r[1])<1e-5);
  if(g)g.m++;else out.push({r,m:1})}
 out.sort((a,b)=>(Math.abs(a.r[1])<1e-6?0:1)-(Math.abs(b.r[1])<1e-6?0:1)||a.r[0]-b.r[0]);
 return out}
function factored(c,groups){
 let parts=[],used=new Set();
 if(Math.abs(c[0]-1)>1e-9)parts.push(fmt(c[0]));
 groups.forEach((g,i)=>{if(used.has(i))return;
  if(Math.abs(g.r[1])<1e-6){let r=g.r[0];
   parts.push('(x'+(r>0?' - '+fmt(r):r<0?' + '+fmt(-r):'')+')'+(g.m>1?supN(g.m):''))}
  else{let j=groups.findIndex((h,k)=>k>i&&Math.abs(h.r[0]-g.r[0])<1e-5&&Math.abs(h.r[1]+g.r[1])<1e-5);
   if(j>=0)used.add(j);
   let b=-2*g.r[0],cc=g.r[0]*g.r[0]+g.r[1]*g.r[1];
   parts.push('('+polyStr([1,b,cc])+')'+(g.m>1?supN(g.m):''))}});
 return parts.join('')||'0'}
function deriv(c){let n=c.length-1,out=[];for(let i=0;i<c.length-1;i++)out.push(c[i]*(n-i));return trim(out)}
function evalAt(c,x){return c.reduce((s,v)=>s*x+v,0)}
function rationalCandidates(c){
 if(!c.every(v=>Math.abs(v-Math.round(v))<1e-9))return null;
 let a=Math.abs(Math.round(c[0])),cc=Math.abs(Math.round(c[c.length-1]));
 if(cc===0)return 'x = 0 is a root, factor out x first';
 let fac=n=>{let o=[];for(let i=1;i<=n;i++)if(n%i===0)o.push(i);return o};
 let set=new Set();fac(cc).forEach(p=>fac(a).forEach(q=>set.add(fmt(p/q))));
 return '± '+[...set].slice(0,14).join(', ± ')}
function steps(c,roots,groups){
 let n=c.length-1,lines=[];
 lines.push('Standard form: '+polyStr(c)+' = 0');
 lines.push('Degree '+n+', so there are '+n+' roots counting repeats and complex roots.');
 if(n===2){let[a,b,cc]=c,D=b*b-4*a*cc;
  lines.push('Discriminant D = b² - 4ac = '+(b<0?'('+fmt(b)+')':fmt(b))+'² - 4('+fmt(a)+')('+fmt(cc)+') = '+fmt(D));
  lines.push(D>0?'D is positive, so two real roots.':D===0?'D is zero, so one repeated root.':'D is negative, so two complex roots.');
  lines.push('x = (-b ± √D) / 2a = ('+fmt(-b)+' ± √'+(D<0?'('+fmt(D)+')':fmt(D))+') / '+fmt(2*a));
  if(D>=0&&Math.abs(Math.sqrt(D)-Math.round(Math.sqrt(D)))<1e-9&&a===1)
   lines.push('It also factors: '+factored(c,groups)+' = 0')}
 else if(n===1){lines.push('Move the constant over and divide: x = '+fmt(roots[0][0]))}
 else{let rc=rationalCandidates(c);
  if(rc)lines.push('Possible rational roots (factors of constant over factors of leading): '+rc);
  let real=groups.filter(g=>Math.abs(g.r[1])<1e-6);
  if(real.length)lines.push('Testing them, these work: '+real.map(g=>'x = '+fmt(g.r[0])).join(', ')+'. Divide each factor out (synthetic division).');
  lines.push('Any roots left are found numerically and checked by putting them back in.')}
 lines.push('Check: sum of roots = '+fmt(-c[1]/c[0])+', product = '+fmt((n%2?-1:1)*c[n]/c[0])+' (Vieta).');
 return lines.join('\n')}
function drawGraph(c,groups){
 let cv=$('graph'),ctx=cv.getContext('2d'),W=cv.width,H=cv.height;
 ctx.clearRect(0,0,W,H);
 let real=groups.filter(g=>Math.abs(g.r[1])<1e-6).map(g=>g.r[0]);
 let span=Math.max(5,...real.map(r=>Math.abs(r)*1.6));
 let xmin=-span,xmax=span,ys=[];
 for(let i=0;i<=200;i++){let x=xmin+(xmax-xmin)*i/200;ys.push(evalAt(c,x))}
 let sorted=[...ys].sort((a,b)=>a-b);
 let ymin=sorted[8],ymax=sorted[192];
 if(ymax-ymin<4){ymax+=2;ymin-=2}
 ymin=Math.min(ymin,-1);ymax=Math.max(ymax,1);
 const X=x=>40+(x-xmin)/(xmax-xmin)*(W-60),Y=y=>20+(ymax-y)/(ymax-ymin)*(H-50);
 ctx.strokeStyle='#e5e7eb';ctx.lineWidth=1;
 for(let gx=Math.ceil(xmin);gx<=xmax;gx++){ctx.beginPath();ctx.moveTo(X(gx),10);ctx.lineTo(X(gx),H-30);ctx.stroke()}
 for(let gy=Math.ceil(ymin);gy<=ymax;gy++){if(gy%(Math.max(1,Math.round((ymax-ymin)/8)))!==0)continue;ctx.beginPath();ctx.moveTo(40,Y(gy));ctx.lineTo(W-20,Y(gy));ctx.stroke()}
 ctx.strokeStyle='#9ca3af';ctx.lineWidth=1.6;
 ctx.beginPath();ctx.moveTo(40,Y(0));ctx.lineTo(W-20,Y(0));ctx.stroke();
 ctx.beginPath();ctx.moveTo(X(0),10);ctx.lineTo(X(0),H-30);ctx.stroke();
 ctx.strokeStyle='#2b6cb0';ctx.lineWidth=2.6;ctx.beginPath();let pen=false;
 for(let i=0;i<=400;i++){let x=xmin+(xmax-xmin)*i/400,y=evalAt(c,x);
  if(y<ymin-2||y>ymax+2){pen=false;continue}
  if(!pen){ctx.moveTo(X(x),Y(y));pen=true}else ctx.lineTo(X(x),Y(y))}
 ctx.stroke();
 ctx.fillStyle='#b23a28';ctx.font='13px Courier New';
 real.forEach(r=>{ctx.beginPath();ctx.arc(X(r),Y(0),5,0,7);ctx.fill();ctx.fillText(fmt(r),X(r)-8,Y(0)+20)});
 ctx.fillStyle='#8a5a12';let yi=c[c.length-1];
 if(yi>=ymin&&yi<=ymax){ctx.beginPath();ctx.arc(X(0),Y(yi),5,0,7);ctx.fill();ctx.fillText(fmt(yi),X(0)+9,Y(yi)-6)}
 ctx.fillStyle='#4b5563';ctx.fillText('x',W-32,Y(0)-8);ctx.fillText('y',X(0)+8,22)}
function render(){
 try{
  $('err').textContent='';
  let c=trim([...coeffs]);coeffs=c;
  let n=c.length-1,roots=solveRoots(c),groups=groupRoots(roots);
  $('eqShow').textContent=polyStr(c)+' = 0';
  $('roots').innerHTML=groups.map(g=>'<div>x = <b>'+fmtC(g.r)+'</b>'+(g.m>1?' <span>(repeated '+g.m+' times)</span>':'')+
    (Math.abs(g.r[1])<1e-6?'':' <span>complex</span>')+'</div>').join('');
  $('fact').textContent=factored(c,groups)+' = 0';
  let names={1:'linear',2:'quadratic',3:'cubic',4:'quartic',5:'quintic'};
  let rows=[['Degree',n+' ('+(names[n]||'degree '+n)+')'],['Leading coefficient',fmt(c[0])],
   ['Real roots',groups.filter(g=>Math.abs(g.r[1])<1e-6).reduce((s,g)=>s+g.m,0)+' of '+n],
   ['y-intercept','(0, '+fmt(c[n])+')'],
   ['End behavior',n%2===0?(c[0]>0?'both ends go up':'both ends go down'):(c[0]>0?'left down, right up':'left up, right down')],
   ['Derivative',"f'(x) = "+polyStr(deriv(c))]];
  if(n===2){let[a,b,cc]=c,D=b*b-4*a*cc,vx=-b/(2*a);
   rows.push(['Discriminant',fmt(D)],['Vertex','('+fmt(vx)+', '+fmt(evalAt(c,vx))+')'],['Axis of symmetry','x = '+fmt(vx)])}
  $('props').innerHTML=rows.map(r=>'<tr><td><b>'+r[0]+'</b></td><td>'+r[1]+'</td></tr>').join('');
  $('steps').textContent=steps(c,roots,groups);
  drawGraph(c,groups);
  window._result=polyStr(c)+' = 0\nRoots: '+groups.map(g=>'x = '+fmtC(g.r)).join(', ')+'\nFactored: '+factored(c,groups)+' = 0';
  let u=new URL(location.href);u.searchParams.set('eq',$('eq').value);history.replaceState(null,'',u);
 }catch(e){$('err').textContent=typeof e==='string'?e:'Check the equation and try again.'}}
function buildCoeffs(){
 let box=$('coeffs');box.innerHTML='';
 for(let p=degree;p>=0;p--){
  let lab=document.createElement('label');
  lab.innerHTML=(p===0?'constant':'x'+(p>1?supN(p):''))+'<input type="number" step="any" id="cf'+p+'" value="'+(coeffs[degree-p]??(p===degree?1:0))+'">';
  box.appendChild(lab);
  lab.querySelector('input').addEventListener('input',()=>{
   coeffs=[];for(let q=degree;q>=0;q--)coeffs.push(parseFloat($('cf'+q).value)||0);
   $('eq').value=polyStr(trim([...coeffs])).replace(/²/g,'^2').replace(/³/g,'^3').replace(/⁴/g,'^4').replace(/⁵/g,'^5')+'=0';
   render()})}
 document.querySelectorAll('.deg button').forEach(b=>b.classList.toggle('on',+b.dataset.d===degree))}
function setDegree(d){degree=d;
 let old=coeffs;coeffs=[];
 for(let p=d;p>=0;p--)coeffs.push(old[old.length-1-p]??(p===d?1:0));
 buildCoeffs();render()}
document.querySelectorAll('.deg button').forEach(b=>b.onclick=()=>setDegree(+b.dataset.d));
$('solve').onclick=()=>{try{coeffs=parseEq($('eq').value);degree=Math.min(5,Math.max(2,coeffs.length-1));
 if(coeffs.length-1>5)degree=5;
 buildCoeffs();render()}catch(e){$('err').textContent=e}};
$('eq').addEventListener('keydown',e=>{if(e.key==='Enter')$('solve').click()});
document.querySelectorAll('.preset').forEach(b=>b.onclick=()=>{$('eq').value=b.dataset.eq;$('solve').click()});
$('evalBtn').onclick=()=>{let x=parseFloat($('evalX').value)||0;
 $('evalOut').textContent='f('+fmt(x)+') = '+fmt(evalAt(coeffs,x))};
$('copyBtn').onclick=()=>{navigator.clipboard&&navigator.clipboard.writeText(window._result||'');$('copyBtn').textContent='Copied'};
$('shareBtn').onclick=()=>{if(navigator.share)navigator.share({title:document.title,url:location.href});
 else{navigator.clipboard&&navigator.clipboard.writeText(location.href);$('shareBtn').textContent='Link copied'}};
let startEq=new URLSearchParams(location.search).get('eq');
if(startEq){$('eq').value=startEq;$('solve').click()}else{buildCoeffs();render()}
"""
LOGO='<svg width="34" height="34" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="7" fill="#ffffff" stroke="#c7d2e0"/><path d="M6 30 Q14 30 17 14 Q19 5 24 5 Q31 5 33 12" fill="none" stroke="#2563eb" stroke-width="3" stroke-linecap="round"/><circle cx="12" cy="29" r="2.6" fill="#dc2626"/><circle cx="28" cy="29" r="2.6" fill="#dc2626"/><line x1="5" y1="29" x2="35" y2="29" stroke="#9ca3af" stroke-width="1.6"/></svg>'
GTM_HEAD="""<!-- Google Tag Manager --><script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-N522VVP5');</script><!-- End Google Tag Manager -->"""
GTM_BODY="""<!-- Google Tag Manager (noscript) --><noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-N522VVP5" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript><!-- End Google Tag Manager (noscript) -->"""
def page(title,desc,body,path="/"):
    return f"""<!DOCTYPE html>
<html lang="en"><head>{GTM_HEAD}<meta charset="utf-8"><meta name="google-site-verification" content="_k0mTVfChgwX4WAms9wFQNTEE1dZUQAmqJ__-41vz5k" /><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{BASE}{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script type="application/ld+json">{json.dumps(schema)}</script>
<style>{CSS}</style></head><body>{GTM_BODY}
<header><div class="logo">{LOGO}<span>Polynomial Equation Calculator</span></div>
<nav><a href="/">Calculator</a><a href="/about/">About</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a></nav></header>
{body}
<footer>© 2026 Polynomial Equation Calculator<br><a href="/about/">About</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a></footer>
</body></html>"""
faq_html="".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in FAQS)
home=f"""<main class="wrap">
<h1>Polynomial Equation Calculator</h1>
<p class="sub">Type an equation like x^2 - 5x + 6 = 0 and get every root, real and complex, plus the factored form, clear steps and a graph with the roots marked.</p>
<section class="board">
<div class="eqrow"><input type="text" id="eq" value="x^2-5x+6=0" aria-label="Polynomial equation" spellcheck="false">
<button class="solve" id="solve">Solve</button></div>
<div class="presets">Try:
<button class="preset" data-eq="x^2-5x+6=0">x²-5x+6</button>
<button class="preset" data-eq="x^2+1=0">x²+1</button>
<button class="preset" data-eq="x^3-6x^2+11x-6=0">cubic</button>
<button class="preset" data-eq="(x-2)(x+3)(x-1)=0">factored</button>
<button class="preset" data-eq="2x^2+4x-6=0">2x²+4x-6</button>
<button class="preset" data-eq="x^4-5x^2+4=0">quartic</button>
<button class="preset" data-eq="x^3-2x-5=0">no neat roots</button></div>
<div class="deg"><span>Or enter coefficients, degree:</span>
<button data-d="2">2 quadratic</button><button data-d="3">3 cubic</button><button data-d="4">4 quartic</button><button data-d="5">5 quintic</button></div>
<div class="coeffs" id="coeffs"></div>
<div class="err" id="err"></div>
</section>
<div class="results">
<section class="panel"><h2 id="eqShow">Roots</h2><div class="roots" id="roots"></div>
<p><b>Factored form</b></p><div class="fact" id="fact"></div>
<div class="btns"><button id="copyBtn">Copy result</button><button id="shareBtn">Share</button></div>
<div class="evalrow"><label for="evalX">Evaluate at x =</label><input type="number" step="any" id="evalX" value="2">
<button id="evalBtn" style="background:#1e40af;color:#ffffff;border:0;border-radius:6px;padding:9px 16px;font-weight:700">Evaluate</button>
<span id="evalOut"></span></div></section>
<section class="panel"><h2>Graph</h2><canvas id="graph" width="640" height="440"></canvas>
<p>Red dots are real roots, where the curve meets the x-axis. The gold dot is the y-intercept.</p></section>
</div>
<section class="panel"><h2>Step by step</h2><div class="steps" id="steps"></div></section>
<section class="panel" style="margin-top:20px"><h2>Key facts</h2><table class="props" id="props"></table></section>

<h2>What this calculator does</h2>
<p>A polynomial equation sets a polynomial equal to zero, like x^3 - 6x^2 + 11x - 6 = 0. Solving it means finding every value of x that makes it true. Those values are called roots or zeros. A degree n polynomial always has n roots if you count repeats and complex roots. That is the fundamental theorem of algebra, and this page lists all of them, not just the easy ones.</p>
<p>You can type the equation the way you write it, with brackets like (x-2)(x+3)=0 and terms on both sides. Or pick a degree from 2 to 5 and type the coefficients. Quadratics are solved exactly with the quadratic formula. Cubics and higher first get checked for neat rational roots, then the rest are found numerically to six decimal places and checked by putting them back in.</p>

<h2>Degree names and root counts</h2>
<table><tr><th>Degree</th><th>Name</th><th>Shape</th><th>Roots</th></tr>
<tr><td>1</td><td>Linear</td><td>2x + 4 = 0</td><td>1 real root</td></tr>
<tr><td>2</td><td>Quadratic</td><td>ax² + bx + c = 0</td><td>2 roots, real or complex pair</td></tr>
<tr><td>3</td><td>Cubic</td><td>ax³ + bx² + cx + d = 0</td><td>3 roots, at least 1 real</td></tr>
<tr><td>4</td><td>Quartic</td><td>degree 4</td><td>4 roots</td></tr>
<tr><td>5</td><td>Quintic</td><td>degree 5</td><td>5 roots, no general formula</td></tr></table>

<h2>Methods, in plain words</h2>
<table><tr><th>Method</th><th>When it works</th><th>Example</th></tr>
<tr><td>Factoring</td><td>Neat whole number roots</td><td>x² - 5x + 6 = (x-2)(x-3)</td></tr>
<tr><td>Quadratic formula</td><td>Every quadratic</td><td>x = (-b ± √(b²-4ac)) / 2a</td></tr>
<tr><td>Rational root theorem</td><td>Whole number coefficients</td><td>Try factors of constant over factors of leading coefficient</td></tr>
<tr><td>Synthetic division</td><td>After one root is found</td><td>Divide it out, then solve the smaller polynomial</td></tr>
<tr><td>Numerical methods</td><td>Degree 5 and messy roots</td><td>Decimal roots, checked by substitution</td></tr></table>
<p>Two quick checks come from Vieta's formulas. The roots add up to minus the second coefficient over the leading coefficient. They multiply to the constant over the leading coefficient, with a sign flip on odd degrees. The step box shows both, so you can check homework answers fast. The derivative and end behavior are listed too, which helps when you sketch the graph by hand.</p>

<h2>Reading the graph and the roots</h2>
<p>Real roots are easy to see. Each one is a point where the curve crosses or touches the x-axis. If a root repeats an even number of times, the curve touches the axis and turns back. If it repeats an odd number of times, the curve crosses through. Complex roots never show on the graph, because the curve stays above or below the axis there. They still count as roots, and they always come in pairs like 2 + 3i and 2 - 3i.</p>
<p>A worked check helps. For x² - 5x + 6 = 0 the roots are 2 and 3, the factored form is (x-2)(x-3), and the graph crosses at those two points with a y-intercept of 6. For x³ - 6x² + 11x - 6 = 0 the roots are 1, 2 and 3. Try both presets above and compare the steps, the graph and the Vieta check. If your homework answer matches all three, it is almost surely right.</p>

<h2>Frequently asked questions</h2>
{faq_html}
</main>
<script>{JS}</script>"""
def simple(name,text):
    return page(f"{name} | Polynomial Equation Calculator",f"{name} page for the free polynomial equation calculator with roots, factored form, steps and graph.",
    f'<main class="wrap"><h1>{name}</h1><section class="panel"><p>{text}</p><p><a href="/">Back to the calculator</a></p></section></main>',"/"+name.lower()+"/")
pages={"index.html":page(TITLE,DESC,home),
"about/index.html":simple("About","This free tool solves polynomial equations and shows all real and complex roots, the factored form, step by step working and a graph. It runs in your browser, so nothing you type is sent anywhere."),
"privacy/index.html":simple("Privacy","This site runs in your browser. Equations you type are not uploaded, stored or shared. Standard analytics may count visits in aggregate if enabled by the site owner."),
"terms/index.html":simple("Terms","This calculator is free for study and homework help. Roots for degree 3 and higher may be rounded decimals, so check important work by substitution before you rely on it.")}
for rel,html in pages.items():
    p=os.path.join(OUT,rel);os.makedirs(os.path.dirname(p),exist_ok=True)
    open(p,"w").write(html)
open(os.path.join(OUT,"404.html"),"w").write(simple("About","That page was not found."))
open(os.path.join(OUT,"favicon.svg"),"w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="7" fill="#ffffff"/><path d="M6 30 Q14 30 17 14 Q19 5 24 5 Q31 5 33 12" fill="none" stroke="#2563eb" stroke-width="3" stroke-linecap="round"/><circle cx="12" cy="29" r="2.6" fill="#dc2626"/><circle cx="28" cy="29" r="2.6" fill="#dc2626"/><line x1="5" y1="29" x2="35" y2="29" stroke="#9ca3af" stroke-width="1.6"/></svg>')
urls=[BASE+"/",BASE+"/about/",BASE+"/privacy/",BASE+"/terms/"]
open(os.path.join(OUT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
 "".join(f"<url><loc>{u}</loc></url>\n" for u in urls)+"</urlset>\n")
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
open(os.path.join(OUT,"llms.txt"),"w").write(f"# Polynomial Equation Calculator\nFree solver for polynomial equations: all real and complex roots, factored form, steps, graph, derivative and Vieta checks.\n{BASE}/\n")
open(os.path.join(OUT,KEY+".txt"),"w").write(KEY)
text=re.sub(r"<script.*?</script>|<style.*?</style>","",home,flags=re.S)
text=re.sub(r"<[^>]+>"," ",text)
print("words",len(text.split()),"faqs",len(FAQS),"key",KEY,"title",len(TITLE),"desc",len(DESC))
assert "—" not in home and "–" not in home
