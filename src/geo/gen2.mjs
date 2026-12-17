import fs from 'fs';
import {feature} from 'topojson-client';
import {geoMercator, geoPath, geoCentroid} from 'd3-geo';
const topo=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-50m.json'));
const all=feature(topo,topo.objects.countries).features;
const W=1000,H=760;
const proj=geoMercator().fitExtent([[0,0],[W,H]],{type:'MultiPoint',coordinates:[[-1,40.5],[31,40.5],[31,57.2],[-1,57.2]]});
const path=geoPath(proj);
let countries='';
for(const f of all){const [lo,la]=geoCentroid(f); if(lo>-30&&lo<50&&la>30&&la<72){const d=path(f); if(d) countries+=`<path d="${d.replace(/(\d+\.\d)\d+/g,'$1')}" class="cty${f.properties.name==='Slovakia'?' sk':''}"/>`;}}
const SRC=proj([19.4,48.75]).map(v=>+v.toFixed(1));
const BTS=proj([17.11,48.15]).map(v=>+v.toFixed(1));
const D={ber:[13.4,52.52],gda:[18.65,54.35],vil:[25.28,54.69],buc:[26.1,44.43],beg:[20.46,44.79],spl:[16.44,43.51],ven:[12.33,45.44],muc:[11.58,48.14],par:[2.35,48.86],ams:[4.9,52.37]};
const rays={};
for(const k in D){const p=proj(D[k]).map(v=>+v.toFixed(1)); const dx=p[0]-SRC[0],dy=p[1]-SRC[1],len=Math.hypot(dx,dy);
 const cx=+(SRC[0]+dx/2-dy*0.12).toFixed(1), cy=+(SRC[1]+dy/2+dx*0.12).toFixed(1);
 const ex=+(p[0]-(p[0]-cx)/Math.hypot(p[0]-cx,p[1]-cy)*11).toFixed(1), ey=+(p[1]-(p[1]-cy)/Math.hypot(p[0]-cx,p[1]-cy)*11).toFixed(1);
 rays[k]={p,d:`M${SRC[0]},${SRC[1]} Q${cx},${cy} ${ex},${ey}`,len:Math.round(len*1.02),ang:Math.atan2(dy,dx)};}
const FL=[[17.59,48.38],[18.09,48.31],[18.04,48.89],[18.74,49.22],[19.15,48.74],[19.67,48.33],[20.30,49.06],[21.24,49.0],[21.26,48.72],[21.92,48.75]].map(p=>proj(p).map(v=>+v.toFixed(1)));
fs.writeFileSync('map2.json',JSON.stringify({countries,SRC,BTS,rays,FL}));
console.log(SRC,BTS,Object.fromEntries(Object.entries(rays).map(([k,v])=>[k,v.p])),countries.length);
