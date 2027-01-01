'use strict';
const B=globalThis.Bukti,$=s=>document.querySelector(s),key='bukti-kerja/v1';
function uid(){return globalThis.crypto?.randomUUID?.()??Date.now().toString(36)+Math.random().toString(36).slice(2)}
function example(title,revision,scope,expected,id,proofs=[]){return {id,title,revision,scope,expected,proofs}}
const seed={version:1,items:[
example('Daftar relawan bisa dibuka ulang','rev-3','Lokal','12 nama tetap urut setelah muat ulang','contoh-a',[{id:'contoh-1',revision:'rev-3',scope:'Lokal',expected:'12 nama tetap urut setelah muat ulang',result:'Cocok',locator:'Arsip contoh / hasil-01.txt',actual:'12 nama tetap urut setelah muat ulang'}]),
example('Kartu jadwal tampil di aplikasi ponsel','rev-2','Native','Pukul 09.00 tetap terbaca pada layar kecil','contoh-b'),
example('Ekspor daftar hadir tetap konsisten','rev-4','Lokal','Kolom nomor urut tetap utuh','contoh-c',[{id:'contoh-2',revision:'rev-4',scope:'Lokal',expected:'Kolom nomor urut tetap utuh',result:'Meleset',locator:'Arsip contoh / ekspor-04.csv',actual:'Nomor urut hilang setelah ekspor'}])
]};
let data={version:1,items:[]},storageOK=true;
function note(t){$('#notice').textContent=t}
try{const raw=localStorage.getItem(key);if(raw)data=B.validate(JSON.parse(raw));}
catch(e){storageOK=false;note('Bacaan penyimpanan bermasalah. Data lama tidak ditimpa; ekspor cadangan hasil sesi ini.')}
function update(next,t){
 data=B.validate(next);if(storageOK){try{localStorage.setItem(key,JSON.stringify(data));}catch(e){storageOK=false}}
 note(storageOK?t:t+' Belum tersimpan pada perangkat; unduh cadangan.');render();
}
function element(tag,cls,text){const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n}
function details(title){const d=element('details');d.append(element('summary','',title));return d}
function field(label,key,val,max,choices){const l=element('label','field',label),n=element(choices?'select':'input');n.name=key;n.required=true;if(choices)for(const val of choices)n.append(new Option(val,val));else n.maxLength=max;n.value=val;l.append(n);return l}
function formButton(f,t){f.append(element('button','primary',t))}
function submit(f,fn){f.addEventListener('submit',e=>{e.preventDefault();try{fn(Object.fromEntries(new FormData(f)))}catch(err){note(err.message)}})}
function mapClaim(id,fn){return {...data,items:data.items.map(c=>c.id===id?fn(c):c)}}
function current(c,p){return p.revision===c.revision&&p.scope===c.scope&&p.expected===c.expected}
function render(){
 $('#demo').hidden=data.items.length>0; const counts=$('#counts');counts.replaceChildren();
 for(const [label,value] of [['Klaim',data.items.length],['Ada bukti cocok',data.items.filter(c=>B.decide(c)[0]==='Ada bukti cocok').length],['Perlu perhatian',data.items.filter(c=>B.decide(c)[0]!=='Ada bukti cocok').length]]){
 const s=element('div','stat',label);s.append(element('strong','',String(value)));counts.append(s)}
 const list=$('#claims');list.replaceChildren();
 for(const c of data.items){
 const [status,why]=B.decide(c), box=element('article','card'),head=element('div','cardhead');
 head.append(element('h3','',c.title),element('span','badge '+(status==='Tertahan'?'stop':status==='Ada bukti cocok'?'good':''),status));
 box.append(head,element('p','meta','Target: '+c.revision+' · '+c.scope+' · '+why),element('p','','Ekspektasi: '+c.expected));
 const add=details('Catat hasil pemeriksaan'),f=element('form');
 f.append(element('p','fine','Hasil ini akan dikaitkan ke target yang tertera di atas.'));
 f.append(field('Hasil','result','Cocok',0,['Cocok','Meleset']),field('Yang benar-benar terlihat','actual','',1200),field('Lokasi bukti (privat)','locator','',600));formButton(f,'Simpan hasil');add.append(f);
 submit(f,vals=>update(mapClaim(c.id, x=>({...x,proofs:[...x.proofs,{id:uid(),revision:c.revision,scope:c.scope,expected:c.expected,...vals}]})),'Hasil dicatat.'));
 const edit=details('Ubah target');const ef=element('form');
 ef.append(element('p','fine','Bukti lama tetap ada, tetapi tidak berlaku untuk target yang berubah.'),field('Revisi','revision',c.revision,120),field('Lingkungan','scope',c.scope,0,B.validScopes),field('Ekspektasi','expected',c.expected,1200));formButton(ef,'Simpan target');edit.append(ef);
 submit(ef,vals=>update(mapClaim(c.id,x=>({...x,...vals})),'Target disimpan.'));
 const past=details('Lihat catatan bukti ('+c.proofs.length+')'), ul=element('ul');
 for(const p of c.proofs)ul.append(element('li','',p.revision+' / '+p.scope+ ' · '+(current(c,p)?'target ini':'target lain')+' · '+p.result+': '+p.actual+' | Ekspektasi: '+p.expected+' | Lokasi: '+p.locator));
 if(!c.proofs.length)past.append(element('p','fine','Belum ada hasil.'));else past.append(ul);
 box.append(add,edit,past);list.append(box);
 }
 if(!data.items.length)list.append(element('p','fine','Belum ada klaim.'));
}
function download(name,value,type){const url=URL.createObjectURL(new Blob([value],{type}));const a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),3000)}
function preview(desc,value,label,fn){
 $('#preview-desc').textContent=desc;$('#preview-content').textContent=value;$('#finish').textContent=label;$('#finish').onclick=()=>{fn();$('#preview').hidden=true};$('#preview').hidden=false;$('#finish').focus();
}
$('#cancel').onclick=()=>{$('#preview').hidden=true};
submit($('#add'),vals=>{update({...data,items:[...data.items,{id:uid(),proofs:[],...vals}]},'Klaim ditambahkan.');$('#add').reset()});
$('#demo').onclick=()=>update(seed,'Contoh fiktif dimuat.');
$('#backup').onclick=()=>download('bukti-kerja-privat.json',JSON.stringify(data,null,2),'application/json');
$('#share').onclick=()=>{
 if(!data.items.length){note('Belum ada klaim untuk diringkas.');return}
 const value=['BUKTI KERJA | RINGKASAN','Ringkasan status, bukan verifikasi independen.','',...data.items.map((c,i)=>(i+1)+'. '+c.scope+' | '+B.decide(c)[0])].join('\n');
 preview('Ringkasan aman menggunakan nomor klaim, lingkungan, dan status saja. Tidak menyertakan judul, revisi, ekspektasi, isi catatan, atau lokasi bukti.',value,'Unduh ringkasan',()=>download('bukti-kerja-ringkasan.txt',value,'text/plain'));
};
$('#input').onchange=async e=>{
 const f=e.target.files[0];e.target.value='';if(!f)return;
 try{
 if(f.size>5*1024*1024)throw Error('Batas impor 5 MB.');
 const incoming=B.validate(JSON.parse(await f.text()));const used=new Set(data.items.map(c=>c.id));const candidates=incoming.items.filter(c=>!used.has(c.id));
 const usedProofs=new Set(data.items.flatMap(c=>c.proofs.map(p=>p.id)));
 if(candidates.some(c=>c.proofs.some(p=>usedProofs.has(p.id))))throw Error('ID bukti bertabrakan; tidak ada perubahan.');
 B.validate({...data,items:[...data.items,...candidates]});
 preview('Impor menambah klaim baru. Klaim lokal dengan ID yang sama tidak ditimpa.',candidates.length+' baru; '+(incoming.items.length-candidates.length)+' dilewati.','Tambahkan',()=>update({...data,items:[...data.items,...candidates]},'Impor selesai.'));
 }catch(err){note('Impor ditolak: '+err.message)}
};
render();
if(location.protocol!=='file:' && 'serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(()=>{});
