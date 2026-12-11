import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { mkdtemp, readdir, readFile, realpath, rm, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { basename, dirname, join } from 'node:path';
import { setTimeout as delay } from 'node:timers/promises';

// Node 22+ and Chromium. Set CHROMIUM to a browser executable if needed.
const cached = join(process.env.LOCALAPPDATA || '', 'ms-playwright');
const builds = (await readdir(cached).catch(() => [])).filter(s => /^chromium-\d+$/.test(s)).sort((a,b) => +b.split('-')[1] - +a.split('-')[1]);
const executable = process.env.CHROMIUM || (builds.length ? join(cached,builds[0],'chrome-win64','chrome.exe') : 'chromium');
const tempRoot = await realpath(tmpdir());
const profile = await realpath(await mkdtemp(join(tempRoot,'fractsls-browser-')));
assert.ok(dirname(profile)===tempRoot&&basename(profile).startsWith('fractsls-browser-'));
const browser = spawn(executable,['--headless=new','--disable-gpu','--no-first-run','--no-default-browser-check','--remote-debugging-port=0',`--user-data-dir=${profile}`,'about:blank'],{stdio:'ignore',windowsHide:true});
let browserError,ws;
browser.on('error', e => { browserError=e });
try {
  let port;
  for(let i=0;i<100&&!port;i++){
    if(browserError)throw browserError;
    port=(await readFile(join(profile,'DevToolsActivePort'),'utf8').catch(()=>'' )).split('\n')[0];
    if(!port)await delay(100);
  }
  assert.ok(port,'Chromium did not expose a debug port');
  const targets=await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
  ws=new WebSocket(targets.find(t=>t.type==='page').webSocketDebuggerUrl);
  await new Promise((resolve,reject)=>{ws.addEventListener('open',resolve,{once:true});ws.addEventListener('error',reject,{once:true})});
  const pending=new Map(),errors=[];let seq=0;
  ws.addEventListener('message',({data})=>{
    const event=JSON.parse(data);
    if(event.method==='Runtime.exceptionThrown')errors.push(event.params.exceptionDetails);
    if(!pending.has(event.id))return;
    const {resolve,reject,timer}=pending.get(event.id);clearTimeout(timer);pending.delete(event.id);
    if(event.error)reject(new Error(event.error.message));else resolve(event.result);
  });
  const cdp=(method,params={})=>new Promise((resolve,reject)=>{
    const id=++seq,timer=setTimeout(()=>{pending.delete(id);reject(new Error(`Timed out: ${method}`))},15000);
    pending.set(id,{resolve,reject,timer});ws.send(JSON.stringify({id,method,params}));
  });
  const metrics=(width,height)=>cdp('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});
  const evaluate=async(expression)=>{
    const result=await cdp('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});
    assert.ok(!result.exceptionDetails,JSON.stringify(result.exceptionDetails));
    return result.result.value;
  };
  await metrics(1440,1000);
  await cdp('Runtime.enable');
  const {frameTree}=await cdp('Page.getFrameTree');
  await cdp('Page.setDocumentContent',{frameId:frameTree.frame.id,html:await readFile(new URL('./index.html',import.meta.url),'utf8')});
  const stats=await evaluate(String.raw`(async()=>{
    const check=(v,m)=>{if(!v)throw Error(m)};
    const tick=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
    const edit=(id,value,event='input')=>{$(id).value=value;$(id).dispatchEvent(new Event(event,{bubbles:true}))};
    $('run').click();$('reset').click();$('step').click();await tick();
    check(t===1&&Math.abs(tau-.6)<1e-12,'SR baseline');
    check(nodes.length===1093,'default count');
    check(runTests().length===15&&runTests().every(([,ok])=>ok),'instrument checks');
    const pixelRatio=()=>$('scene').width/$('scene').getBoundingClientRect().width;
    check(Math.abs(pixelRatio()-2)<.01,'default rendering at 2×');
    edit('density','4');edit('scaleExact','32','change');edit('windowSpan','1');await tick();
    check(Math.abs(pixelRatio()-4)<.01,'4× rendering');
    check(config().decade===32&&config().s===32*Math.LN10&&Math.abs(tau-.6)<1e-12,'positive edge and scale independence');
    check(scaleWindow(config().decade,1).lo===31,'edge window');
    edit('scaleExact','-31.234','change');edit('windowSpan','64');edit('omega','4');await tick();
    check(config().decade===-31.234&&num('scaleExact')===config().decade,'fine scale input');
    check(Number($('plotInfo').dataset.samples)>6600,'wide range sampling');
    edit('amplitude','linear');await tick();check($('plotInfo').dataset.axis==='linear','linear amplitude mode');
    const canvas=$('scaleplot'),cr=canvas.getBoundingClientRect();
    canvas.dispatchEvent(new MouseEvent('click',{clientX:cr.left+(PLOT_LEFT+cr.width-PLOT_RIGHT)/2,clientY:cr.top+45}));
    await tick();check(Math.abs(config().decade)<.1,'plot click picks scale');
    const rootBefore=nodes[1].pos.slice();
    edit('depth','8');await tick();check(nodes.length===9841&&nodes[1].pos.every((v,k)=>v===rootBefore[k]),'depth extends the same scene');
    check(runTests().every(([,ok])=>ok),'instrument checks at maximum scene size');
    edit('branch','4');await tick();check(config().depth===6&&nodes.length===5461,'branch budget');
    edit('branch','2');edit('depth','12');await tick();check(nodes.length===8191,'binary depth');
    $('vp').click();await tick();
    check(view==='state'&&proj.every(p=>Number.isFinite(p.x)&&Number.isFinite(p.y)),'state projection at max resolution');
    $('vh').click();$('fit').click();await tick();
    const canvasScene=$('scene'),r=canvasScene.getBoundingClientRect(),p0=proj[0],x0=r.left+p0.x,y0=r.top+p0.y;
    const wheel=new WheelEvent('wheel',{clientX:x0,clientY:y0,deltaY:-1500,cancelable:true});
    canvasScene.dispatchEvent(wheel);
    await tick();
    const ax=wheel.clientX-r.left,ay=wheel.clientY-r.top;
    check(zoom>5&&Math.hypot(proj[0].x-ax-(p0.x-ax)*zoom,proj[0].y-ay-(p0.y-ay)*zoom)<.01,'wheel zoom anchors under cursor');
    $('focusNode').click();await tick();
    check(Math.hypot(proj[0].x-r.width/2,proj[0].y-r.height/2)<.01,'focus centers selected node');
    $('fit').click();await tick();check(zoom===1&&focus===null,'fit clears zoom and focus');
    let blob;const create=URL.createObjectURL;
    URL.createObjectURL=b=>{blob=b;return create(b)};
    const click=HTMLAnchorElement.prototype.click;HTMLAnchorElement.prototype.click=()=>{};
    try{$('export').click()}finally{URL.createObjectURL=create;HTMLAnchorElement.prototype.click=click}
    const data=JSON.parse(await blob.text());
    check(data.version==='0.2.0'&&data.hierarchy.count===8191&&data.scale.window.span===64&&Number.isFinite(data.scale.dimension_profile),'JSON export payload');
    $('defaults').click();await tick();
    check(config().decade===0&&config().depth===6&&config().density==='2'&&num('scaleExact')===0,'reset settings');
    return {checks:$('testsummary').textContent,canvas:$('cameraInfo').textContent};
  })()`);
  if(process.env.FRACTSLS_SCREENSHOT){
    const {data}=await cdp('Page.captureScreenshot',{format:'png'});
    await writeFile(process.env.FRACTSLS_SCREENSHOT,Buffer.from(data,'base64'));
  }
  await metrics(390,844);
  const mobile=await evaluate(`new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r({
    scroll:document.documentElement.scrollWidth,
    client:document.documentElement.clientWidth
  }))))`);
  assert.equal(mobile.scroll,mobile.client,'mobile horizontal overflow');
  assert.deepEqual(errors,[]);
  console.log(stats);
  console.log('Desktop and mobile browser checks passed.');
} finally {
  ws?.close();
  browser.kill();
  for(let i=0;i<20;i++){try{await rm(profile,{recursive:true,force:true});break}catch{await delay(150)}}
}
