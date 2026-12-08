/* Central de guias NexumCell: busca na página, busca em todos os guias, imagens ampliadas e botão de voltar ao topo */
(function(){
  const $=(s,e=document)=>e.querySelector(s), $$=(s,e=document)=>[...e.querySelectorAll(s)];
  const sem=t=>String(t||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');
  const esc=t=>String(t||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  // imagens: toque para ampliar
  document.addEventListener('click',e=>{ const im=e.target.closest('.fig img'); if(im){ const z=document.createElement('div'); z.className='zoom'; z.innerHTML=`<img src="${im.src}" alt="">`; z.onclick=()=>z.remove(); document.body.appendChild(z); } });
  document.addEventListener('keydown',e=>{ if(e.key==='Escape') $('.zoom')?.remove(); });
  // voltar ao topo
  const sb=$('.subir'); if(sb) addEventListener('scroll',()=>sb.classList.toggle('on',scrollY>600),{passive:true});
  // busca
  const q=$('#q'); if(!q) return;
  const blocos=()=>$$('[data-busca]');
  const global=document.body.dataset.global==='1';
  let indice=null;
  async function carregarIndice(){
    if(indice) return indice; indice=[];
    const paginas=[['guia-do-vendedor.html','Guia do Vendedor'],['guia-do-gerente.html','Guia do Gerente'],['mensagens.html','Mensagens prontas'],['resolve-rapido.html','Resolve Rápido'],['faq.html','Perguntas frequentes'],['codigos.html','Códigos de erro']];
    await Promise.all(paginas.map(async([url,nome])=>{ try{ const h=await (await fetch(url,{cache:'no-cache'})).text(), d=new DOMParser().parseFromString(h,'text/html');
      d.querySelectorAll('[data-busca]').forEach(b=>{ const t=(b.querySelector('h2,summary,.tt')||b).textContent.trim().replace(/\s+/g,' '); indice.push({url:url+(b.id?'#'+b.id:''),pag:nome,t,txt:b.textContent.replace(/\s+/g,' ')}); }); }catch(e){} }));
    return indice;
  }
  let tm; q.addEventListener('input',()=>{ clearTimeout(tm); tm=setTimeout(buscar,180); });
  async function buscar(){
    const termo=sem(q.value.trim()), palavras=termo.split(/\s+/).filter(w=>w.length>1);
    if(global){ const box=$('#res'), conteudo=$('#conteudo'); if(!palavras.length){ box.classList.remove('on'); conteudo.classList.remove('oculto'); return; }
      const idx=await carregarIndice(), r=idx.map(x=>({x,s:palavras.reduce((a,w)=>a+(sem(x.t).includes(w)?3:0)+(sem(x.txt).includes(w)?1:0),0)})).filter(o=>o.s>=palavras.length).sort((a,b)=>b.s-a.s).slice(0,30);
      box.innerHTML=r.length?r.map(({x})=>{ const i=sem(x.txt).indexOf(palavras[0]); const tr=x.txt.slice(Math.max(0,i-60),i+140); return `<a class="it" href="${x.url}"><small>${esc(x.pag)}</small><b>${esc(x.t)}</b><small>${esc(tr)}...</small></a>`; }).join(''):'<div class="vazio">Não encontramos nada com essa palavra. Tente outra, como "trava", "pix", "contrato" ou o código do erro.</div>';
      box.classList.add('on'); conteudo.classList.add('oculto'); return; }
    let n=0; blocos().forEach(b=>{ const ok=!palavras.length||palavras.every(w=>sem(b.textContent).includes(w)); b.classList.toggle('oculto',!ok); if(ok) n++; if(ok&&palavras.length&&b.tagName==='DETAILS') b.open=true; if(!palavras.length&&b.tagName==='DETAILS') b.open=false; });
    $$('[data-grupo]').forEach(g=>g.classList.toggle('oculto',!!palavras.length&&!g.querySelector('[data-busca]:not(.oculto)')));
    const v=$('#vazio'); if(v) v.classList.toggle('oculto',n>0);
  }
  const p=new URLSearchParams(location.search).get('q'); if(p){ q.value=p; buscar(); }
})();
/* dez/2026: copiar mensagens, mandar no WhatsApp e checklists que lembram do que já foi feito no dia */
(function(){
  document.addEventListener('click',e=>{
    const c=e.target.closest('[data-copiar]'); if(c){ const t=document.getElementById(c.dataset.copiar)?.innerText||''; (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{ const o=c.textContent; c.textContent='Copiado ✓'; c.classList.add('ok'); setTimeout(()=>{ c.textContent=o; c.classList.remove('ok'); },1600); },()=>prompt('Copie o texto:',t)); return; }
    const w=e.target.closest('[data-wa]'); if(w){ const t=document.getElementById(w.dataset.wa)?.innerText||''; window.open('https://wa.me/?text='+encodeURIComponent(t),'_blank','noopener'); }
  });
  const dia=new Date().toISOString().slice(0,10);
  document.querySelectorAll('.check[data-id]').forEach(l=>{ const k='nxchk:'+l.dataset.id+':'+dia; let s={}; try{ s=JSON.parse(localStorage.getItem(k)||'{}'); }catch(e){}
    l.querySelectorAll('input').forEach((i,n)=>{ i.checked=!!s[n]; i.closest('li').classList.toggle('feito',i.checked);
      i.addEventListener('change',()=>{ s[n]=i.checked; i.closest('li').classList.toggle('feito',i.checked); try{ localStorage.setItem(k,JSON.stringify(s)); }catch(e){} }); }); });
})();
/* dez/2026: "Isso resolveu?" em cada assunto (as respostas vão para o dono melhorar os textos) */
(function(){
  const pag=(location.pathname.split('/').pop()||'index.html').replace('.html','');
  if(!['guia-do-vendedor','guia-do-gerente','resolve-rapido','codigos'].includes(pag)) return;
  let api=null; const base=()=>api||(api=fetch('assets/api.json',{cache:'no-cache'}).then(r=>r.json()).then(j=>String(j.api||'').replace(/\/$/,'')).catch(()=>''));
  document.querySelectorAll('section.assunto[id]').forEach(sec=>{
    const k='nxfb:'+pag+':'+sec.id, d=document.createElement('div');
    d.style.cssText='display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:14px;padding-top:12px;border-top:1px dashed var(--linha);font-size:14px;color:var(--sub)';
    if(localStorage.getItem(k)){ d.textContent='Obrigado pela resposta!'; sec.appendChild(d); return; }
    d.innerHTML='<span>Isso resolveu?</span><button class="bt" data-u="1">👍 Sim</button><button class="bt" data-u="0">👎 Não</button>';
    d.addEventListener('click',async e=>{ const b=e.target.closest('[data-u]'); if(!b) return; const util=b.dataset.u==='1';
      d.innerHTML=util?'Que bom! Obrigado.':'Obrigado. Vamos melhorar este texto. Se precisar agora, abra o chat do SOLUTION e escreva <b>atendente</b>.';
      try{ localStorage.setItem(k,'1'); }catch(er){}
      try{ const u=await base(); if(u) fetch(u+'/api/guia-feedback',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({pagina:pag,secao:sec.id,util})}); }catch(er){} });
    sec.appendChild(d);
  });
})();
