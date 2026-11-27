(function(){
  var root=document.documentElement;
  var tg=document.getElementById('theme-toggle');
  if(tg)tg.addEventListener('click',function(){
    var cur=root.dataset.theme||'dark';
    var next=cur==='dark'?'light':'dark';root.dataset.theme=next;
    try{localStorage.setItem('lr-theme',next)}catch(e){}
  });

  /* ---------- lightbox on chapter pages ---------- */
  var lb=document.getElementById('lightbox');
  if(lb){
    var figs=[].slice.call(document.querySelectorAll('.slide')),i=0;
    var img=document.getElementById('lb-img'),cap=document.getElementById('lb-cap');
    function show(k){i=(k+figs.length)%figs.length;var im=figs[i].querySelector('img');
      img.src=im.src;img.alt=im.alt;cap.textContent=im.alt+'  ('+(i+1)+' / '+figs.length+')';}
    function open(k){show(k);lb.hidden=false;document.body.style.overflow='hidden';lb.querySelector('.lb-close').focus();}
    function close(){lb.hidden=true;document.body.style.overflow='';}
    figs.forEach(function(f,k){f.querySelector('.slide-open').addEventListener('click',function(){open(k)})});
    lb.querySelector('.lb-close').addEventListener('click',close);
    lb.querySelector('.lb-prev').addEventListener('click',function(){show(i-1)});
    lb.querySelector('.lb-next').addEventListener('click',function(){show(i+1)});
    lb.addEventListener('click',function(e){if(e.target===lb)close()});
    document.addEventListener('keydown',function(e){
      if(lb.hidden)return;
      if(e.key==='Escape')close();else if(e.key==='ArrowRight')show(i+1);else if(e.key==='ArrowLeft')show(i-1);
    });
  }

  /* ---------- presenter ---------- */
  var pres=document.getElementById('presenter');
  if(pres){
    var data=JSON.parse(document.getElementById('slide-data').textContent);
    var title=document.getElementById('p-title'),stage=document.getElementById('p-stage'),
        pimg=document.getElementById('p-img'),fill=document.getElementById('p-fill'),count=document.getElementById('p-count');
    var idx=-1; // -1 = title screen
    function go(k,push){
      idx=Math.max(-1,Math.min(data.length-1,k));
      if(idx<0){title.hidden=false;stage.hidden=true;count.textContent='Title';fill.style.width='0';}
      else{title.hidden=true;stage.hidden=false;var d=data[idx];pimg.src=d.src;pimg.alt='Slide '+d.n+(d.t?': '+d.t:'');
        count.textContent='Slide '+d.n+' / '+data[data.length-1].n;fill.style.width=((idx+1)/data.length*100)+'%';
        if(idx+1<data.length){var pre=new Image();pre.src=data[idx+1].src;}
        if(push!==false)history.replaceState(null,'','#'+d.n);}
      if(idx<0&&push!==false)history.replaceState(null,'',location.pathname);
    }
    function fromHash(){var n=parseInt(location.hash.slice(1),10);
      if(n){for(var k=0;k<data.length;k++){if(data[k].n===n){go(k,false);return}}}go(-1,false);}
    fromHash();
    document.getElementById('p-prev').onclick=function(){go(idx-1)};
    document.getElementById('p-next').onclick=function(){go(idx+1)};
    stage.onclick=function(){go(idx+1)};title.onclick=function(){go(0)};
    function full(){if(document.fullscreenElement)document.exitFullscreen();else pres.requestFullscreen&&pres.requestFullscreen();}
    document.getElementById('p-full').onclick=full;
    document.addEventListener('keydown',function(e){
      if(e.ctrlKey||e.metaKey||e.altKey)return;
      var k=e.key;
      if(k==='ArrowRight'||k==='PageDown'||k===' '||k==='Enter'){e.preventDefault();go(idx+1)}
      else if(k==='ArrowLeft'||k==='PageUp'||k==='Backspace'){e.preventDefault();go(idx-1)}
      else if(k==='Home')go(-1);else if(k==='End')go(data.length-1);
      else if(k==='f'||k==='F')full();
      else if(k==='g'||k==='G'){var v=parseInt(prompt('Go to slide number (2–'+data[data.length-1].n+')'),10);
        if(v){for(var j=0;j<data.length;j++){if(data[j].n===v){go(j);break}}}}
    });
    window.addEventListener('hashchange',fromHash);
    pres.focus();
  }
})();
