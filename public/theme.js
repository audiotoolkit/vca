// Light is the default; dark applies only when the visitor chooses it.
(function(){
const root=document.documentElement;let theme='light';
try{if(localStorage.getItem('studyscore-theme')==='dark')theme='dark';}catch(e){}
root.dataset.theme=theme;
document.addEventListener('DOMContentLoaded',function(){
const nav=document.querySelector('header nav');if(!nav)return;
const b=document.createElement('button');b.type='button';b.className='theme-toggle';
const label=()=>{b.textContent=root.dataset.theme==='dark'?'☀️ Light':'🌙 Dark';};
b.addEventListener('click',()=>{root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';try{localStorage.setItem('studyscore-theme',root.dataset.theme);}catch(e){}label();});
label();nav.insertBefore(b,nav.querySelector('div'));
});
})();
