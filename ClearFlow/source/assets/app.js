const menu=document.querySelector('.menu');
const nav=document.querySelector('.nav');
menu?.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));menu.textContent=open?'Close ✕':'Menu ☰';nav.classList.toggle('open',open)});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav?.classList.contains('open')){menu.click();menu.focus()}});
document.querySelectorAll('form[data-demo]').forEach(form=>form.addEventListener('submit',event=>{event.preventDefault();if(!form.reportValidity())return;const status=form.querySelector('[role=status]');status.textContent='Demo complete. Your request was not sent, and no appointment has been booked.';status.focus();}));

document.addEventListener('keydown',event=>{if(event.key==='Escape')for(const panel of document.querySelectorAll('header details.premium-mobile-nav[open]')){panel.open=false;panel.querySelector('summary')?.focus();}});
