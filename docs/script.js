'use strict';
const $ = (s) => document.querySelector(s);
const qa = (s) => Array.from(document.querySelectorAll(s));
let currentLang = 'en';
const words = {
 en:{copy:'Hash copied.',select:'Select and copy the hash manually.',checking:'Computing SHA-256 locally…',match:'MATCH — exact approved-proposal RC1 archive.',mismatch:'NO MATCH — selected bytes differ from RC1.',unavailable:'Browser SHA-256 is unavailable here. Use the terminal verification command below.',error:'Unable to read this file. Try again or use the terminal command.',oversize:'This file is too large for the local preview checker. Use the terminal command.'},
 fa:{copy:'هش کپی شد.',select:'هش را به‌صورت دستی انتخاب و کپی کنید.',checking:'محاسبه SHA-256 به‌صورت محلی…',match:'تطابق دارد — آرشیو دقیق RC1.',mismatch:'تطابق ندارد — بایت‌های انتخاب‌شده با RC1 متفاوت‌اند.',unavailable:'محاسبه SHA-256 در این مرورگر در دسترس نیست. از فرمان ترمینال زیر استفاده کنید.',error:'خواندن فایل ناموفق بود. دوباره تلاش کنید یا از فرمان ترمینال استفاده کنید.',oversize:'حجم فایل برای محاسبه‌گر پیش‌نمایش زیاد است. از فرمان ترمینال استفاده کنید.'}
};
function languageFromURL(){
 const requested=new URLSearchParams(location.search).get('lang');
 if(requested==='fa'||requested==='en')return requested;
 try{const stored=localStorage.getItem('lsds-language');if(stored==='fa'||stored==='en')return stored;}catch{}
 return 'en';
}
function setLanguage(lang){
 currentLang=lang==='fa'?'fa':'en';
 document.documentElement.lang=currentLang;
 document.documentElement.dir=currentLang==='fa'?'rtl':'ltr';
 qa('[data-language]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.language===currentLang)));
 qa('img[data-alt-fa]').forEach(img=>{if(!img.dataset.altEn)img.dataset.altEn=img.alt;img.alt=currentLang==='fa'?img.dataset.altFa:img.dataset.altEn;});
 qa('[data-local-nav]').forEach(link=>{
  if(!link.dataset.baseHref)link.dataset.baseHref=link.getAttribute('href');
  const href=link.dataset.baseHref;
  const [path,hash]=href.split('#');
  if(path)link.setAttribute('href',path+(currentLang==='fa'?'?lang=fa':'?lang=en')+(hash?'#'+hash:''));
 });
 try{localStorage.setItem('lsds-language',currentLang);}catch{}
}
qa('[data-language]').forEach(b=>b.addEventListener('click',()=>setLanguage(b.dataset.language)));
setLanguage(languageFromURL());
const copyButton=$('#copy-hash'),hashNode=$('#release-hash'),copyStatus=$('#copy-status');
if(copyButton&&hashNode&&copyStatus){
 copyButton.addEventListener('click',async()=>{
  try{if(!navigator.clipboard)throw Error('no clipboard');await navigator.clipboard.writeText(hashNode.textContent.trim());copyStatus.textContent=words[currentLang].copy;}
  catch{const range=document.createRange();range.selectNodeContents(hashNode);const selection=window.getSelection();selection.removeAllRanges();selection.addRange(range);copyStatus.textContent=words[currentLang].select;}
 });
}
const input=$('#archive-file'),result=$('#hash-result');
if(input&&result){
 input.addEventListener('change', async()=>{
  const file=input.files&&input.files[0]; if(!file)return;
  result.className='hash-result';result.textContent=words[currentLang].checking;
  if(file.size>100*1024*1024){result.textContent=words[currentLang].oversize;return;}
  if(!globalThis.crypto||!crypto.subtle){result.textContent=words[currentLang].unavailable;return;}
  try{
   const bytes=await file.arrayBuffer();
   const digest=await crypto.subtle.digest('SHA-256',bytes);
   const hex=Array.from(new Uint8Array(digest),x=>x.toString(16).padStart(2,'0')).join('');
   const match=hex==='947673d2436d46c2ac9ca921a38515a0f03574b15de663a15fc84f1155a4c36b';
   result.className='hash-result '+(match?'match':'mismatch');
   result.textContent=(match?words[currentLang].match:words[currentLang].mismatch)+' ';
   const code=document.createElement('code');code.dir='ltr';code.textContent=hex;result.appendChild(code);
  }catch{result.textContent=words[currentLang].error;}
 });
}

// v1.3: contextual navigation, an inclusive milestone rail, native topic disclosures.
(function(){
 const navLinks=Array.from(document.querySelectorAll('.site-nav a'));
 const navTargets=navLinks.map(a=>{
  const href=new URL(a.getAttribute('href'),location.href);
  const canonicalPath=p=>p.replace(/\/index\.html$/, '/');
  const currentPath=canonicalPath(href.pathname)===canonicalPath(location.pathname);
  const target=currentPath?document.getElementById(href.hash.slice(1)||'stone-001'):null;
  return {a,target};
 }).filter(x=>x.target);
 function activeNav(){
  const line=window.innerWidth<=780?45:125;
  let selected=navTargets[0];
  for(const candidate of navTargets)if(candidate.target.getBoundingClientRect().top<=line)selected=candidate;
  for(const link of navLinks)link.removeAttribute('aria-current');
  if(selected)selected.a.setAttribute('aria-current','location');
 }
 let waiting=false;
 function scheduleNav(){if(!waiting){waiting=true;requestAnimationFrame(()=>{waiting=false;activeNav();});}}
 window.addEventListener('scroll',scheduleNav,{passive:true});
 window.addEventListener('resize',scheduleNav);
 window.addEventListener('hashchange',scheduleNav);
 activeNav();
 const rails=Array.from(document.querySelectorAll('[data-event-link]'));
 function selectEvent(id,focus){
  const article=document.getElementById(id);
  if(!article)return;
  for(const a of rails){
   const selected=a.dataset.eventLink===id;
   if(selected)a.setAttribute('aria-current','step'); else a.removeAttribute('aria-current');
   const row=document.getElementById(a.dataset.eventLink);
   if(row){if(selected)row.dataset.selected='true';else delete row.dataset.selected;}
  }
  if(focus){article.focus({preventScroll:true});article.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});}
 }
 rails.forEach(a=>a.addEventListener('click',e=>{
  e.preventDefault();
  const id=a.dataset.eventLink;
  selectEvent(id,true);
  try{history.replaceState(null,'','#'+id);}catch{}
 }));
 if(location.hash.startsWith('#event-'))selectEvent(location.hash.slice(1),false);
 document.documentElement.classList.add('local-native-ui-ready');
 const groups=Array.from(document.querySelectorAll('.inquiry-group'));
 const controls=Array.from(document.querySelectorAll('[data-inquiry-action]'));
 controls.forEach(button=>button.addEventListener('click',()=>{
  const open=button.dataset.inquiryAction==='open';
  groups.forEach(group=>{group.open=open;});
 }));

 // Explicit plain keyboard activation on the native primary controls.
 // With scripts disabled, details/summary and ordinary links retain browser defaults.
 document.querySelectorAll('.inquiry-group > summary,.local-file-set > summary').forEach(summary=>{
  summary.addEventListener('keydown',event=>{
   if((event.key!=='Enter'&&event.key!==' ')||event.repeat||event.altKey||event.ctrlKey||event.metaKey)return;
   event.preventDefault();
   const group=summary.parentElement;
   group.open=!group.open;
  });
 });
 const languageButtons=Array.from(document.querySelectorAll('.language button[data-language]'));
 languageButtons.forEach((button,index)=>{
  button.addEventListener('keydown',event=>{
   if(event.repeat||event.altKey||event.ctrlKey||event.metaKey)return;
   if(event.key==='Enter'||event.key===' '){event.preventDefault();button.click();return}
   if(event.key==='ArrowLeft'||event.key==='ArrowRight'){
    event.preventDefault();
    const next=languageButtons[(index+(event.key==='ArrowRight'?1:-1)+languageButtons.length)%languageButtons.length];
    next.focus();next.click();
   }
  });
 });
})();
