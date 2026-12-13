window.__clickText = async (t, lvl=3) => {
  const c=[...document.querySelectorAll('body *')].filter(e=>(e.innerText||'').trim()==t);
  if(!c.length) return 'NOTFOUND '+t;
  const el=c[c.length-1];
  let p=el; for(let i=0;i<lvl&&p.parentElement;i++) p=p.parentElement;
  p.click(); await new Promise(r=>setTimeout(r,1500)); return 'ok '+el.tagName;
};
