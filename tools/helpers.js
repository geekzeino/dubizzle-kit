window.__sleep=ms=>new Promise(r=>setTimeout(r,ms));
window.__byText=(t)=>{const c=[...document.querySelectorAll('body *')].filter(e=>(e.innerText||'').trim()==t&&e.offsetParent!==null);return c[c.length-1]};
window.__clickText=async(t,lvl=0)=>{let el=__byText(t);if(!el)return 'NOTFOUND '+t;for(let i=0;i<lvl&&el.parentElement;i++)el=el.parentElement;el.click();await __sleep(1200);return 'ok'};
window.__setVal=(el,v)=>{const proto=Object.getPrototypeOf(el);Object.getOwnPropertyDescriptor(proto,'value').set.call(el,v);el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}));el.dispatchEvent(new Event('blur',{bubbles:true}));};
