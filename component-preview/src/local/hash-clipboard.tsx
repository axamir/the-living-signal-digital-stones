// Original local preview implementation; exact local text and clipboard API.
import React,{useEffect,useState} from 'react';
export function HashClipboard({value,label,copied,manual}:{value:string;label:string;copied:string;manual:string}){
 const [status,setStatus]=useState('');
 useEffect(()=>{const fallback=document.getElementById('copy-hash');if(fallback)fallback.hidden=true;return()=>{if(fallback)fallback.hidden=false}},[]);
 async function copy(){
  try{
   if(!navigator.clipboard)throw new Error('Clipboard API unavailable');
   await navigator.clipboard.writeText(value);
   setStatus(copied);
  }catch{
   const node=document.getElementById('release-hash');
   if(node){const range=document.createRange();range.selectNodeContents(node);const selection=getSelection();selection?.removeAllRanges();selection?.addRange(range);}
   setStatus(manual);
  }
 }
 return <div className="evidence-copy"><button type="button" className="btn subtle" onClick={copy} aria-label={label}>{label} <span aria-hidden="true">⧉</span></button><span className="fine" role="status" aria-live="polite">{status}</span></div>;
}
