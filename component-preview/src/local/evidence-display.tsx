// Original local preview implementation. No registry component source used.
import React,{useState} from 'react';
type Props={original:string;replay:string;originalLabel:string;replayLabel:string;instruction:string;rangeLabel:string;}
export function EvidenceDisplay({original,replay,originalLabel,replayLabel,instruction,rangeLabel}:Props){
 const [portion,setPortion]=useState(50);
 const selected=portion===100?'original':portion===0?'replay':'split';
 return <section className="evidence-display" aria-label={rangeLabel}>
  <div className="evidence-display-frame" dir="ltr">
   <img className="evidence-replay" src={replay} alt={replayLabel} draggable={false}/>
   <div className="evidence-original" style={{clipPath:'inset(0 '+(100-portion)+'% 0 0)'}}><img src={original} alt={originalLabel} draggable={false}/></div>
   {portion>0&&portion<100&&<span className="evidence-divider" aria-hidden="true" style={{left:portion+'%'}}><span className="evidence-grip">‹ ›</span></span>}
   <input className="evidence-range" type="range" min="0" max="100" step="1" value={portion} aria-label={rangeLabel} aria-valuenow={portion} aria-valuetext={originalLabel+' '+portion+'%, '+replayLabel+' '+(100-portion)+'%'} onChange={event=>setPortion(event.currentTarget.valueAsNumber)} />
  </div>
  <div className="evidence-controls"><button type="button" aria-pressed={selected==='original'} onClick={()=>setPortion(100)}>{originalLabel}</button><button type="button" aria-pressed={selected==='replay'} onClick={()=>setPortion(0)}>{replayLabel}</button><button type="button" aria-pressed={selected==='split'} onClick={()=>setPortion(50)} aria-label={rangeLabel}>50 / 50</button></div>
  <p className="fine evidence-instruction">{instruction}</p>
 </section>;
}
