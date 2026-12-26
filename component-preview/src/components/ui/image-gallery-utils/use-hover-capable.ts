// Local adapter for helper absent from the retrieved registry source.
import {useEffect,useState} from 'react';
export function useHoverCapable(){const [val,setVal]=useState(false);useEffect(()=>{const q=matchMedia('(hover:hover) and (pointer:fine)');const fn=()=>setVal(q.matches);fn();q.addEventListener('change',fn);return ()=>q.removeEventListener('change',fn)},[]);return val;}
