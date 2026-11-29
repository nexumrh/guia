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
    const paginas=[['guia-do-vendedor.html','Guia do Vendedor'],['resolve-rapido.html','Resolve Rápido'],['faq.html','Perguntas frequentes'],['codigos.html','Códigos de erro']];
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
