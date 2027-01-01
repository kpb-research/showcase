'use strict';
(function(root){
const validScopes=['Lokal','Native','Produksi'];
function short(v,limit){if(typeof v!=='string'||!v.trim()||v.length>limit)throw Error('Isian kosong atau terlalu panjang.');return v.trim()}
function optional(v,limit){return v===''?'':short(v,limit)}
function scope(v){if(!validScopes.includes(v))throw Error('Lingkungan tidak dikenal.');return v}
function validate(d){
 if(!d||d.version!==1||!Array.isArray(d.items)||d.items.length>250)throw Error('Format portofolio tidak valid.');
 const ids=new Set(), proofIds=new Set();return {version:1,items:d.items.map(c=>{
 const id=short(c.id,120);if(ids.has(id))throw Error('ID klaim duplikat.');ids.add(id);
 if(!Array.isArray(c.proofs)||c.proofs.length>250)throw Error('Daftar bukti tidak valid.');
 const claim={id,title:short(c.title,180),revision:short(c.revision,120),scope:scope(c.scope),expected:short(c.expected,1200),proofs:[]};
 claim.proofs=c.proofs.map(p=>{const id=short(p.id,120);if(proofIds.has(id))throw Error('ID bukti duplikat.');proofIds.add(id);
 if(!['Cocok','Meleset'].includes(p.result))throw Error('Hasil tidak valid.');
 return {id,revision:short(p.revision,120),scope:scope(p.scope),result:p.result,locator:short(p.locator,600),actual:short(p.actual,1200),expected:short(p.expected,1200)};});return claim;})};
}
function decide(c){
 const match=c.proofs.filter(p=>p.revision===c.revision&&p.scope===c.scope&&p.expected===c.expected);
 if(match.some(p=>p.result==='Meleset'))return ['Tertahan','Ada hasil yang meleset pada target ini.'];
 if(match.some(p=>p.result==='Cocok'))return ['Ada bukti cocok','Bukti tercatat untuk target ini. Bukan persetujuan rilis.'];
 return ['Belum terbukti','Belum ada hasil pada revisi, lingkungan, dan ekspektasi ini.'];
}
function report(d){const lines=['BUKTI KERJA | RINGKASAN','Status berbasis catatan, bukan verifikasi independen.'];for(const c of validate(d).items){
 const [label,why]=decide(c);
 lines.push('',c.title, 'Target: '+c.revision+' / '+c.scope, 'Ekspektasi: '+c.expected, 'Status: '+label+'. '+why);
 for(const p of c.proofs.filter(p=>p.revision===c.revision&&p.scope===c.scope&&p.expected===c.expected))lines.push('• '+p.result+': '+p.actual+' | Bukti: '+p.locator);
 }return lines.join('\n')}
const api={validate,decide,report,validScopes};
if(typeof module!=='undefined')module.exports=api;else root.Bukti=api;
})(globalThis);
