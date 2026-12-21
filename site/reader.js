'use strict';
const $=s=>document.querySelector(s), main=$('main'), [toc,pages]=paper;
const cn=document.documentElement.lang==='zh-CN';
if(cn)toc.forEach((item,i)=>item[1]=labelsZH[i]);
history.scrollRestoration='manual';
const narrow=matchMedia('(max-width:960px)');
let scale=1,at=1,stack=[],query='';
function menu(open){
 document.body.classList.toggle('closed',!open);
 $('#menu').setAttribute('aria-expanded',String(open));
}
menu(!narrow.matches);
$('#menu').onclick=()=>menu(document.body.classList.contains('closed'));
narrow.onchange=()=>menu(!narrow.matches);
function node(parent,tag,text=''){
 const e=document.createElement(tag);e.textContent=text;parent.append(e);return e;
}
function box(e,[x,y,w,h]){
 Object.assign(e.style,{left:x+'%',top:y+'%',width:w+'%',height:h+'%'});
}
const ctx=document.createElement('canvas').getContext('2d');
ctx.font='100px serif';
async function draw(el){
 if(el.dataset.busy)return;
 el.dataset.busy='1';
 const [aspect,encoded,lines,links]=pages[+el.dataset.i];
 const zip=Uint8Array.from(atob(encoded),c=>c.charCodeAt(0));
 const bytes=await new Response(new Blob([zip]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
 if(!el.dataset.busy)return;
 const img=node(el,'img');img.alt='';
 img.src=URL.createObjectURL(new Blob([bytes],{type:'image/svg+xml'}));
 for(const b of lines){
  const line=node(el,'span',b[4]);box(line,b);
  line.style.fontSize=b[3]/aspect+'cqw';
  line.style.transform='scaleX('+(100*b[2]*aspect/b[3]/ctx.measureText(b[4]).width)+')';
  if(query&&b[4].toLowerCase().includes(query))line.className='mark';
 }
 for(const b of links){
  const a=node(el,'a');box(a,b);a.href='#page-'+b[4];a.title=(cn?'跳至第 '+b[4]+' 页':'Go to page '+b[4]);a.setAttribute('aria-label',a.title);
  a.onclick=e=>{e.preventDefault();go(b[4],Math.max(0,b[5]-.06))};
 }
}
const observer=new IntersectionObserver(entries=>entries.forEach(({target, isIntersecting})=>{
 if(isIntersecting)draw(target);
 else if(target.dataset.busy){
  const img=target.querySelector('img');if(img)URL.revokeObjectURL(img.src);
  target.replaceChildren();delete target.dataset.busy;
 }
}),{root:main,rootMargin:'160% 0px'});
const sheets=pages.map(([aspect],i)=>{
 const el=node(main,'div');el.className='sheet';el.dataset.i=i;el.id='page-'+(i+1);
 el.setAttribute('aria-label','Page '+(i+1));el.style.aspectRatio=aspect;observer.observe(el);return el;
});
$('#jump').max=$('#count').textContent=pages.length;
function go(n,f=0,remember=true){
 n=Math.min(pages.length,Math.max(1,Math.round(n)||1));
 if(remember)stack.push([at,(main.scrollTop-sheets[at-1].offsetTop)/sheets[at-1].offsetHeight]);
 $('#back').disabled=!stack.length;
 if(narrow.matches)menu(false);
 const el=sheets[n-1];main.scrollTo(0,el.offsetTop+el.offsetHeight*f);
 syncPage(n);
 scroll();
}
$('#back').onclick=()=>go(...stack.pop(),false);
$('#jump').onchange=e=>go(+e.target.value);
$('#jump').onkeydown=e=>{if(e.key==='Enter')e.target.blur()};
function entry(parent,label,n,f=0){
 const a=node(parent,'a',label);node(a,'small',n);a.href='#page-'+n;
 a.onclick=e=>{e.preventDefault();go(n,f)};return a;
}
const rows=toc.map(([level,label,n,y])=>{
 const a=entry($('nav'),label,n,Math.max(0,y-.045));if(level>1)a.className='sub';return a;
});
// Keep explicit destinations even when the viewport cannot align their top edge.
let alignedTop=null, addressTimer;
function writeAddress(){
 const hash='#page-'+at;
 if(location.hash!==hash)history.replaceState(null,'',hash);
}
function syncPage(n,fromScroll=false){
 if(!fromScroll)alignedTop=main.scrollTop;
 at=n;
 if(document.activeElement!==$('#jump'))$('#jump').value=at;
 $('.lang').hash='page-'+at;
 clearTimeout(addressTimer);
 if(fromScroll)addressTimer=setTimeout(writeAddress,90);
 else writeAddress();
}
function scroll(){
 if(main.scrollTop!==alignedTop){
  alignedTop=null;
  const bottom=main.scrollHeight-main.clientHeight-main.scrollTop<=1;
  const current=bottom?pages.length:sheets.findIndex(el=>el.offsetTop+el.offsetHeight>main.scrollTop+40)+1;
  if(current&&current!==at)syncPage(current,true);
 }
 $('progress').value=main.scrollTop/Math.max(1,main.scrollHeight-main.clientHeight);
 const idx=toc.findLastIndex(([l,t,n,y])=>n<at||(n===at&&y<=(main.scrollTop+main.clientHeight*.28-sheets[n-1].offsetTop)/sheets[n-1].offsetHeight));
 rows.forEach((row,i)=>row.toggleAttribute('aria-current',i===idx));
}
main.onscroll=scroll;
$('#jump').onblur=()=>{$('#jump').value=at};
window.addEventListener('hashchange',()=>go(+location.hash.slice(6)||1,0,false));
function zoom(v){
 const el=sheets[at-1],y=(main.scrollTop-el.offsetTop)/el.offsetHeight;
 scale=Math.min(3,Math.max(.65,v));main.style.setProperty('--scale',scale);
 main.scrollTop=el.offsetTop+el.offsetHeight*Math.max(0,y);main.scrollLeft=(main.scrollWidth-main.clientWidth)/2;
 syncPage(at);scroll();
 $('#fit').textContent=Math.round(scale*100)+'%';
}
$('#minus').onclick=()=>zoom(scale/1.2);$('#plus').onclick=()=>zoom(scale*1.2);$('#fit').onclick=()=>zoom(1);
function dark(on){document.documentElement.classList.toggle('dark',on);$('#theme').setAttribute('aria-pressed',String(on))}
try{dark(localStorage.getItem('gpc-dark')==='1')}catch{}
$('#theme').onclick=()=>{dark(!document.documentElement.classList.contains('dark'));try{localStorage.setItem('gpc-dark',+document.documentElement.classList.contains('dark'))}catch{}};
$('#search').oninput=e=>{
 query=e.target.value.trim().toLowerCase();const hits=$('#hits');hits.replaceChildren();$('nav').hidden=!!query;
 main.querySelectorAll('span').forEach(l=>l.classList.toggle('mark',!!query&&l.textContent.toLowerCase().includes(query)));
 if(!query)return;
 const count=node(hits,'small');let total=0;
 pages.forEach((p,i)=>{const b=p[2].find(l=>l[4].toLowerCase().includes(query));if(b){entry(hits,b[4],i+1,Math.max(0,b[1]/100-.15));total++}});
 count.textContent=total+(cn?' 页匹配':' matching pages');
};
document.onkeydown=e=>{if(e.key==='Escape')menu(false);if((e.ctrlKey||e.metaKey)&&e.key==='f'){e.preventDefault();menu(true);$('#search').focus()}};
go(+location.hash.slice(6)||1,0,false);
// Preserve an explicit paper link when changing viewport width reflows the sheets.
let readerWidth=innerWidth;
window.addEventListener('resize',()=>{
 if(innerWidth===readerWidth)return;
 readerWidth=innerWidth;
 if(alignedTop!==null)go(at,0,false);
});
