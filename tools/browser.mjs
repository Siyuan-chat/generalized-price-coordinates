// Exercise local files in a clean Chrome profile using the DevTools pipe. No web server.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {tmpdir} from 'node:os';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
import {setTimeout as wait} from 'node:timers/promises';

const dir=resolve(process.argv[2] || 'site');
const base=pathToFileURL(dir+'/').href;
const profile=fs.mkdtempSync(join(tmpdir(),'gpc-'));
const browser=process.env.CHROME || (process.platform==='darwin'
  ? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' : 'google-chrome');
const chrome=spawn(browser,['--headless','--remote-debugging-pipe','--disable-background-networking',
  '--no-first-run','--no-default-browser-check','--user-data-dir='+profile],
  {stdio:['ignore','ignore','inherit','pipe','pipe']});
const result={pages:[],homes:[],sections:[],readers:[],errors:[]};
const pending=new Map();
let next=0, sessionId, buffer='', file, loads=0;
chrome.stdio[4].setEncoding('utf8').on('data',chunk=>{
  const messages=(buffer+chunk).split('\0');
  buffer=messages.pop();
  for(const text of messages){
    const {id,method,params,result:value,error,sessionId:source}=JSON.parse(text);
    if(source===sessionId && method==='Page.loadEventFired')loads++;
    if(pending.has(id)){
      const request=pending.get(id);
      pending.delete(id);
      clearTimeout(request.timer);
      if(error)request.reject(Error(request.method+' on '+file+': '+error.message));
      else request.resolve(value);
    }else if(method==='Runtime.exceptionThrown'||(method==='Log.entryAdded'&&params.entry.level==='error')){
      result.errors.push([file,params.exceptionDetails?.exception?.description || params.entry?.text]);
    }
  }
});
function call(method,params={}){
  return new Promise((resolve,reject)=>{
    const id=++next;
    const timer=setTimeout(()=>reject(Error('Chrome timed out: '+method)),15000);
    pending.set(id,{resolve,reject,timer,method});
    chrome.stdio[3].write(JSON.stringify({id,method,params,sessionId})+'\0');
  });
}
async function js(expression){
  const r=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true,userGesture:true});
  if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description||r.exceptionDetails.text);
  return r.result?.value;
}
async function until(expr){
  for(let i=0;i<160;i++){
    if(await js(expr))return;
    await wait(40);
  }
  throw Error(file+' failed '+expr+' at '+await js('location.href'));
}
async function loaded(name){
  file=name;
  await until('location.href==='+JSON.stringify(base+file)+" && document.readyState==='complete'");
  await js('document.fonts.ready.then(()=>true)');
  await wait(50);
}
// Do not evaluate JS in a document Chrome is replacing. Count events before
// starting navigation so a fast local load cannot beat the command response.
async function navigate(action,name){
  const previous=loads;
  const response=await action();
  if(response?.errorText)throw Error(name+' '+response.errorText);
  // A fragment change in the same document has no load event.
  if(response?.frameId && !response.loaderId)return;
  for(let i=0;i<375;i++){
    if(loads>previous)return;
    await wait(40);
  }
  throw Error('No load event for '+name);
}
async function go(name){
  await navigate(()=>call('Page.navigate',{url:base+name}),name);
  await loaded(name);
}
async function switchLanguage(name){
  // Finish the evaluation before the actual click replaces its JS context.
  await navigate(()=>js("void setTimeout(()=>document.querySelector('.lang').click(),0)"),name);
  await loaded(name);
}
const size=width=>call('Emulation.setDeviceMetricsOverride',
  {width,height:width<700?844:960,deviceScaleFactor:1,mobile:false});
const click=selector=>js('document.querySelector('+JSON.stringify(selector)+').click()');
async function shot(name){
  if(!process.env.GPC_SCREENSHOTS)return;
  const picture=await call('Page.captureScreenshot',{format:'png'});
  fs.writeFileSync(join(process.env.GPC_SCREENSHOTS,name+'.png'),Buffer.from(picture.data,'base64'));
}
const pageIs=n=>until("document.querySelector('#jump')?.value==='"+n+"' && location.hash==='#page-"+n+
  "' && document.querySelector('.lang').hash===location.hash && document.querySelector('#page-"+n+" img')?.naturalWidth>0");
const jump=n=>js("(e=>{e.value="+n+";e.dispatchEvent(new Event('change'))})(document.querySelector('#jump'))");
try{
  const {targetId}=await call('Target.createTarget',{url:'about:blank'});
  sessionId=(await call('Target.attachToTarget',{targetId,flatten:true})).sessionId;
  await call('Runtime.enable');
  await call('Log.enable');
  await call('Page.enable');
  result.version=(await call('Browser.getVersion')).product;
  const html=fs.readdirSync(dir).filter(f=>f.endsWith('.html')).sort();
  assert.equal(html.length,26);
  for(const name of html){
    await size(390);
    await go(name+(name.startsWith('read-')?'#page-1':''));
    if(name.startsWith('read-'))await pageIs(1);
    if(name.startsWith('index')){
      const info=await js("({top:document.getElementById('papers').offsetTop,first:document.querySelector('section').id,plot:document.querySelectorAll('#plot polyline').length,links:new Set(Array.from(document.links,a=>a.pathname).filter(p=>p.endsWith('.html'))).size})");
      assert.equal(info.first,'papers');
      assert(info.plot && info.links>=12);
      result.homes.push({name,...info});
      await click('a[href="#papers"]');
      await until("location.hash==='#papers' && Math.abs(document.getElementById('papers').getBoundingClientRect().top)<160");
      if(name==='index.zh.html')await shot('papers-mobile');
    }
    for(const width of [320,390,768,1024,1440]){
      await size(width);
      await js('new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(()=>done(true))))');
      const delta=await js('document.documentElement.scrollWidth-innerWidth');
      assert(delta<=1,name+' overflow '+delta+' at '+width);
      result.pages.push({name,width,delta});
    }
  }
  await size(390);
  for(const lang of ['.zh','']){
    const other=lang?'':'.zh';
    for(const i of ['I','II','III','IV','V']){
      const hash='#p'+i;
      await go('verification'+lang+'.html'+hash);
      await switchLanguage('verification'+other+'.html'+hash);
      const y=await js('document.querySelector(location.hash).getBoundingClientRect().top');
      assert(y>=-1&&y<180,'section not visible '+file+' '+y);
      result.sections.push({file,y});
      const name='read-'+i+lang+'.html';
      await go(name+'#page-7');
      await pageIs(7);
      await js("document.querySelector('main').scrollTop=document.getElementById('page-16').offsetTop+15");
      await pageIs(16);
      const before=await js('performance.timeOrigin');
      await navigate(()=>call('Page.reload',{ignoreCache:true}),file);
      await until('performance.timeOrigin!=='+before+" && document.readyState==='complete'");
      await pageIs(16);
      const from=await js("pages.findIndex((p,i)=>i>0&&p[3].some(l=>l[4]!==i+1&&l[4]!==pages.length))+1");
      assert(from>0);
      await jump(from);
      await pageIs(from);
      const target=await js("(()=>{const a=Array.from(document.querySelectorAll('#page-"+from+" a')).find(el=>el.hash!=='#page-"+from+"'&&el.hash!=='#page-'+pages.length);a.click();return Number(a.hash.slice(6))})()");
      await pageIs(target);
      assert(await js("(()=>{const r=document.querySelector(location.hash).getBoundingClientRect();return r.bottom>87&&r.top<innerHeight})()"));
      await click('#back');
      await pageIs(from);
      await js("const input=document.querySelector('#search');input.value='the';input.dispatchEvent(new Event('input'))");
      assert(await js("document.querySelectorAll('#hits a').length>0"));
      const last=await js("Number(document.querySelector('#jump').max)");
      await jump(last);
      await pageIs(last);
      await click('#plus');
      await pageIs(last);
      await click('#fit');
      await pageIs(last);
      await jump(7);
      await js("document.querySelector('main').scrollTop=document.querySelector('main').scrollHeight");
      await pageIs(last);
      if(i==='III'&&lang)await shot('III-end');
      await switchLanguage('read-'+i+other+'.html#page-'+last);
      await pageIs(last);
      if(i==='III'&&lang)await shot('III-switched');
      result.readers.push({name,from,target,returned:from,restored:16,last,switched:file});
    }
  }
  assert.deepEqual(result.errors,[]);
  console.log(JSON.stringify(result,null,2));
}finally{
  if(result.errors.length)console.error(result.errors);
  if(chrome.exitCode===null){
    const closed=once(chrome,'exit');
    await call('Browser.close');
    await closed;
  }
  fs.rmSync(profile,{recursive:true,force:true});
}
