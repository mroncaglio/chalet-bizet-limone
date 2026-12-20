(function(){
  // header style on scroll + mobile menu
  var top=document.querySelector('.top'),menu=document.querySelector('.menu'),burger=document.querySelector('.burger');
  function hs(){top.classList.toggle('solid',window.scrollY>60||menu.classList.contains('open'))}
  window.addEventListener('scroll',hs,{passive:true});hs();
  burger.addEventListener('click',function(){var o=menu.classList.toggle('open');burger.setAttribute('aria-expanded',o);hs()});
  menu.addEventListener('click',function(e){if(e.target.tagName==='A'){menu.classList.remove('open');burger.setAttribute('aria-expanded',false);hs()}});
  // hero slider
  var slides=[].slice.call(document.querySelectorAll('.slide')),dots=[].slice.call(document.querySelectorAll('.dot')),cur=0,timer;
  function load(s){if(!s.style.backgroundImage)s.style.backgroundImage='url('+s.dataset.bg+')'}
  function go(i){cur=(i+slides.length)%slides.length;load(slides[cur]);load(slides[(cur+1)%slides.length]);
    slides.forEach(function(s,k){s.classList.toggle('on',k===cur)});dots.forEach(function(d,k){d.classList.toggle('on',k===cur)});restart()}
  function restart(){clearInterval(timer);timer=setInterval(function(){go(cur+1)},6000)}
  window.addEventListener('load',function(){load(slides[1])});
  document.querySelector('.arrow.next').onclick=function(){go(cur+1)};document.querySelector('.arrow.prev').onclick=function(){go(cur-1)};
  dots.forEach(function(d){d.onclick=function(){go(+d.dataset.i)}});
  var hero=document.querySelector('.hero'),sx=null;
  hero.addEventListener('touchstart',function(e){sx=e.touches[0].clientX},{passive:true});
  hero.addEventListener('touchend',function(e){if(sx===null)return;var dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)go(cur+(dx<0?1:-1));sx=null});
  restart();
  // reviews carousel (3 per view desktop)
  var track=document.querySelector('.rv-track'),cards=[].slice.call(track.children),rd=document.querySelector('.rv-dots'),page=0,rt;
  function per(){return window.innerWidth<=640?1:window.innerWidth<=980?2:3}
  function pages(){return Math.ceil(cards.length/per())}
  function draw(){rd.innerHTML='';for(var i=0;i<pages();i++){var b=document.createElement('button');b.setAttribute('aria-label',i+1);b.dataset.i=i;if(i===page)b.className='on';b.onclick=function(){rgo(+this.dataset.i)};rd.appendChild(b)}}
  function rgo(i){var n=pages();page=(i+n)%n;track.style.transform='translateX('+(-100*page)+'%)';[].forEach.call(rd.children,function(b,k){b.classList.toggle('on',k===page)});rrestart()}
  function rrestart(){clearInterval(rt);rt=setInterval(function(){rgo(page+1)},8000)}
  document.querySelector('.rv-arrow.next').onclick=function(){rgo(page+1)};document.querySelector('.rv-arrow.prev').onclick=function(){rgo(page-1)};
  var vp=document.querySelector('.rv-viewport'),rx=null;
  vp.addEventListener('touchstart',function(e){rx=e.touches[0].clientX},{passive:true});
  vp.addEventListener('touchend',function(e){if(rx===null)return;var dx=e.changedTouches[0].clientX-rx;if(Math.abs(dx)>40)rgo(page+(dx<0?1:-1));rx=null});
  window.addEventListener('resize',function(){if(page>=pages())page=0;draw();rgo(page)});
  draw();rgo(0);
  // lightbox
  var links=[].slice.call(document.querySelectorAll('.gallery .g')),lb=document.querySelector('.lb'),li=lb.querySelector('img'),lc=0;
  function show(i){lc=(i+links.length)%links.length;li.src=links[lc].href;li.alt=links[lc].querySelector('img').alt;lb.hidden=false}
  links.forEach(function(a,i){a.onclick=function(e){e.preventDefault();show(i)}});
  lb.querySelector('.lb-x').onclick=function(){lb.hidden=true};lb.querySelector('.lb-n').onclick=function(){show(lc+1)};lb.querySelector('.lb-p').onclick=function(){show(lc-1)};
  lb.addEventListener('click',function(e){if(e.target===lb)lb.hidden=true});
  document.addEventListener('keydown',function(e){if(lb.hidden)return;if(e.key==='Escape')lb.hidden=true;if(e.key==='ArrowRight')show(lc+1);if(e.key==='ArrowLeft')show(lc-1)});
  // Smoobu booking widget (Limone only), loaded when the section is near
  var sm=document.getElementById('smoobu');
  if(sm&&sm.dataset.src){var io=new IntersectionObserver(function(en){if(en[0].isIntersecting){io.disconnect();
    var s=document.createElement('script');s.src='https://login.smoobu.com/js/Settings/BookingToolIframe.js';
    s.onload=function(){BookingToolIframe.initialize({url:sm.dataset.src,baseUrl:'https://login.smoobu.com',target:'#smoobu'})};document.body.appendChild(s)}},{rootMargin:'600px'});io.observe(sm)}
  var y=document.querySelector('.yr');if(y)y.textContent=new Date().getFullYear();
})();
document.addEventListener('click',function(e){document.querySelectorAll('details.lp[open]').forEach(function(d){if(!d.contains(e.target))d.removeAttribute('open')})});
