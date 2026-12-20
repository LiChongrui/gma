const { spawn } = require('child_process');
const http = require('http');
const WebSocket = require('ws');
const EDGE = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const PORT = 9411;
const URL = 'http://127.0.0.1:8899/docs/UserGuide/climet/index/SPI.html';
const sleep = ms => new Promise(r => setTimeout(r, ms));
function getJson(url) {
  return new Promise((res, rej) => {
    http.get(url, r => { let d=''; r.on('data',c=>d+=c); r.on('end',()=>{ try{res(JSON.parse(d))}catch(e){rej(e)} }) }).on('error', rej);
  });
}
(async () => {
  const proc = spawn(EDGE, ['--headless','--disable-gpu',`--remote-debugging-port=${PORT}`,`--user-data-dir=${process.env.TEMP}/edge_cdp`, '--window-size=760,700','about:blank'], { stdio:'ignore' });
  try {
    let wsUrl = null;
    for (let i=0;i<30;i++){ await sleep(400); try { const tabs = await getJson(`http://127.0.0.1:${PORT}/json`); const p = tabs.find(t=>t.type==='page'); if(p){wsUrl=p.webSocketDebuggerUrl;break} } catch(e){} }
    const ws = new WebSocket(wsUrl);
    await new Promise((r,j)=>{ws.on('open',r);ws.on('error',j)});
    let mid=0; const pend=new Map();
    ws.on('message', m => { const x = JSON.parse(m); if (x.id && pend.has(x.id)) { pend.get(x.id)(x); pend.delete(x.id); } });
    const send = (method, params={}) => new Promise(r => { const id = ++mid; pend.set(id, r); ws.send(JSON.stringify({id, method, params})); });
    await send('Page.enable'); await send('Page.navigate',{url:URL}); await sleep(2500);
    const expr = `(() => {
      const out = [];
      document.querySelectorAll('.theme-reco-vdoing-content, [vp-content], .vp-doc, div[class*=content]').length ? document.querySelectorAll('div.math-block') : document.querySelectorAll('div.math-block').forEach(b => {
        const label = (b.previousElementSibling||{}).textContent||'';
        const br = b.getBoundingClientRect();
        const d = b.querySelector('.katex-display') || b;
        const dr = d.getBoundingClientRect();
        const bases = [...b.querySelectorAll('.katex-html > .base')].map(e => { const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.right)] });
        out.push({label, box:[Math.round(br.left),Math.round(br.right),Math.round((br.left+br.right)/2)],
                  disp:[Math.round(dr.left),Math.round(dr.right),Math.round((dr.left+dr.right)/2)],
                  bases});
      });
      return JSON.stringify(out);
    })()`;
    const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true });
    console.log(r.result.result.value);
  } catch (e) { console.log('ERR', e.message); }
  finally { try { proc.kill(); } catch(e){} }
  process.exit(0);
})();

