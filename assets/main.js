// JS minimal : menu mobile, en-tête opaque au défilement, message du formulaire (démo).
(function(){
  var h=document.querySelector('.site-header'),b=document.querySelector('.burger'),n=document.getElementById('nav');
  function s(){h.classList.toggle('solid',window.scrollY>40)}
  s();window.addEventListener('scroll',s,{passive:true});
  if(b&&n){
    b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
    n.addEventListener('click',function(e){if(e.target.tagName==='A'){n.classList.remove('open');b.setAttribute('aria-expanded','false')}});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'){n.classList.remove('open');b.setAttribute('aria-expanded','false')}});
  }
  var f=document.getElementById('contact-form');
  if(f){f.addEventListener('submit',function(e){
    // TODO : brancher sur le traitement réel (formulaire hébergé conforme RGPD, ou e-mail sécurisé) puis retirer ce preventDefault.
    if(!f.getAttribute('action')||f.getAttribute('action')==='#'){
      e.preventDefault();
      var m=document.getElementById('form-msg');m.style.display='block';m.focus();
    }
  })}
})();
