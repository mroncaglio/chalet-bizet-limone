(function(){
  // header: transparent over the home hero, solid elsewhere + mobile menu
  var top=document.querySelector('.top'),menu=document.querySelector('.menu'),burger=document.querySelector('.burger');
  var hasHero=!!document.querySelector('.hero');
  function hs(){top.classList.toggle('solid',!hasHero||window.scrollY>60||(menu&&menu.classList.contains('open')))}
  window.addEventListener('scroll',hs,{passive:true});hs();
  if(burger&&menu){
    burger.addEventListener('click',function(){var o=menu.classList.toggle('open');burger.setAttribute('aria-expanded',o);hs()});
    menu.addEventListener('click',function(e){if(e.target.tagName==='A'){menu.classList.remove('open');burger.setAttribute('aria-expanded',false);hs()}});
  }
  // hero slider
  var slides=[].slice.call(document.querySelectorAll('.slide'));
  if(slides.length){
    var dots=[].slice.call(document.querySelectorAll('.dot')),cur=0,timer;
    var load=function(s){if(!s.style.backgroundImage)s.style.backgroundImage='url('+s.dataset.bg+')'};
    var restart=function(){clearInterval(timer);timer=setInterval(function(){go(cur+1)},6000)};
    var go=function(i){cur=(i+slides.length)%slides.length;load(slides[cur]);load(slides[(cur+1)%slides.length]);
      slides.forEach(function(s,k){s.classList.toggle('on',k===cur)});dots.forEach(function(d,k){d.classList.toggle('on',k===cur)});restart()};
    window.addEventListener('load',function(){load(slides[1])});
    document.querySelector('.arrow.next').onclick=function(){go(cur+1)};document.querySelector('.arrow.prev').onclick=function(){go(cur-1)};
    dots.forEach(function(d){d.onclick=function(){go(+d.dataset.i)}});
    var hero=document.querySelector('.hero'),sx=null;
    hero.addEventListener('touchstart',function(e){sx=e.touches[0].clientX},{passive:true});
    hero.addEventListener('touchend',function(e){if(sx===null)return;var dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)go(cur+(dx<0?1:-1));sx=null});
    restart();
  }
  // reviews carousel (3 per view desktop)
  var track=document.querySelector('.rv-track');
  if(track){
    var cards=[].slice.call(track.children),rd=document.querySelector('.rv-dots'),page=0,rt;
    var per=function(){return window.innerWidth<=640?1:window.innerWidth<=980?2:3};
    var pages=function(){return Math.ceil(cards.length/per())};
    var rrestart=function(){clearInterval(rt);rt=setInterval(function(){rgo(page+1)},8000)};
    var rgo=function(i){var n=pages();page=(i+n)%n;track.style.transform='translateX('+(-100*page)+'%)';[].forEach.call(rd.children,function(b,k){b.classList.toggle('on',k===page)});rrestart()};
    var draw=function(){rd.innerHTML='';for(var i=0;i<pages();i++){var b=document.createElement('button');b.setAttribute('aria-label',i+1);b.dataset.i=i;if(i===page)b.className='on';b.onclick=function(){rgo(+this.dataset.i)};rd.appendChild(b)}};
    document.querySelector('.rv-arrow.next').onclick=function(){rgo(page+1)};document.querySelector('.rv-arrow.prev').onclick=function(){rgo(page-1)};
    var vp=document.querySelector('.rv-viewport'),rx=null;
    vp.addEventListener('touchstart',function(e){rx=e.touches[0].clientX},{passive:true});
    vp.addEventListener('touchend',function(e){if(rx===null)return;var dx=e.changedTouches[0].clientX-rx;if(Math.abs(dx)>40)rgo(page+(dx<0?1:-1));rx=null});
    window.addEventListener('resize',function(){if(page>=pages())page=0;draw();rgo(page)});
    draw();rgo(0);
  }
  // lightbox
  var links=[].slice.call(document.querySelectorAll('.gallery .g')),lb=document.querySelector('.lb');
  if(links.length&&lb){
    var li=lb.querySelector('img'),lc=0;
    var show=function(i){lc=(i+links.length)%links.length;li.src=links[lc].href;li.alt=links[lc].querySelector('img').alt;lb.hidden=false};
    links.forEach(function(a,i){a.onclick=function(e){e.preventDefault();show(i)}});
    lb.querySelector('.lb-x').onclick=function(){lb.hidden=true};lb.querySelector('.lb-n').onclick=function(){show(lc+1)};lb.querySelector('.lb-p').onclick=function(){show(lc-1)};
    lb.addEventListener('click',function(e){if(e.target===lb)lb.hidden=true});
    document.addEventListener('keydown',function(e){if(lb.hidden)return;if(e.key==='Escape')lb.hidden=true;if(e.key==='ArrowRight')show(lc+1);if(e.key==='ArrowLeft')show(lc-1)});
  }
  // Smoobu booking widget (Limone only)
  var sm=document.getElementById('smoobu');
  if(sm&&sm.dataset.src){var io=new IntersectionObserver(function(en){if(en[0].isIntersecting){io.disconnect();
    var s=document.createElement('script');s.src='https://login.smoobu.com/js/Settings/BookingToolIframe.js';
    s.onload=function(){BookingToolIframe.initialize({url:sm.dataset.src,baseUrl:'https://login.smoobu.com',target:'#smoobu'})};document.body.appendChild(s)}},{rootMargin:'600px'});io.observe(sm)}

  // booking request form -> WhatsApp with all details
  [].forEach.call(document.querySelectorAll('form.rq'),function(f){
    var a=f.elements.arr,d=f.elements.dep,today=new Date().toISOString().slice(0,10);a.min=today;d.min=today;
    a.addEventListener('change',function(){if(a.value){d.min=a.value;if(d.value&&d.value<=a.value)d.value=''}});
    f.addEventListener('submit',function(e){e.preventDefault();var err=f.querySelector('.rq-err');
      if(!a.value||!d.value||!f.elements.g.value||d.value<=a.value){err.textContent=f.dataset.req;err.hidden=false;return}err.hidden=true;
      var fmt=function(v){var p=v.split('-');return p[2]+'/'+p[1]+'/'+p[0]};
      var lines=[f.dataset.intro,'',f.dataset.lArr+': '+fmt(a.value),f.dataset.lDep+': '+fmt(d.value),f.dataset.lG+': '+f.elements.g.value];
      if(f.elements.n.value.trim())lines.push(f.dataset.lN+': '+f.elements.n.value.trim());
      if(f.elements.m.value.trim()){lines.push('');lines.push(f.elements.m.value.trim())}
      window.open('https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(lines.join('\n')),'_blank','noopener')});
  });
  var y=document.querySelector('.yr');if(y)y.textContent=new Date().getFullYear();
})();
document.addEventListener('click',function(e){document.querySelectorAll('details.lp[open]').forEach(function(d){if(!d.contains(e.target))d.removeAttribute('open')})});
