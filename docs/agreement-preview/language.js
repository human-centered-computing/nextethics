(()=>{"use strict";
const picker=document.querySelector("[data-language]");
if(picker){picker.hidden=false;picker.addEventListener("submit",e=>{e.preventDefault();const s=picker.elements.language;const target=s.value;if(Array.from(s.options).some(o=>o.value===target)&&/^[a-z]{2}(?:-[A-Z]{2})?\.html$/.test(target))location.assign(target);});}
const form=document.querySelector("[data-translate]");if(!form)return;
const tr=new URLSearchParams(location.search).get("ui")==="tr";
const words=tr?["Sözleşmeyi başka bir dilde oku","10 hazır dile dön","Hedef dil adı veya kodu (ör. İtalyanca ya da it)","Cihazda çevir","Yapay zekâya vermek için metni hazırla","Otomatik çeviri taslağı; resmî sözleşme değildir.","Cihazda çeviri bu tarayıcıda veya bu dil için kullanılamıyor. İstersen alttaki metni kendi yapay zekâna kopyala.","Çevriliyor…","Sade metni indir","Dil gir.","Sözleşme metni alınamadı; lütfen tekrar dene.","Aşağıdaki metni kopyalayıp seçtiğin yapay zekâya verebilirsin. Site onu başka bir servise göndermez."]:["Read the agreement in another language","Back to the 10 prepared languages","Target language name or code (e.g. Italian or it)","Translate on this device","Prepare text for an AI assistant","Automatic draft translation; not an official agreement.","On-device translation is unavailable in this browser or for this language. You can copy the text below into your own AI assistant.","Translating…","Download plain text","Enter a language.","The agreement could not be loaded. Please try again.","Copy the text below into an AI assistant of your choice. This site does not send it to another service."];
document.documentElement.lang=tr?"tr":"en";document.title=words[0]+" · NextEthics";
document.querySelectorAll("[data-word]").forEach(e=>{e.textContent=words[Number(e.dataset.word)]});
document.querySelector("[data-back]").href=tr?"tr.html":"index.html";
const input=document.querySelector("#target"), status=document.querySelector("[role=status]"), output=document.querySelector("#translated"), handoff=document.querySelector("#handoff"), download=document.querySelector("#download");
const names=new Intl.DisplayNames([tr?"tr":"en"],{type:"language",fallback:"none"});
const codes="aa ab ae af ak am an ar as av ay az ba be bg bh bi bm bn bo br bs ca ce ch co cr cs cu cv cy da de dv dz ee el en eo es et eu fa ff fi fj fo fr fy ga gd gl gn gu gv ha he hi ho hr ht hu hy hz ia id ie ig ii ik io is it iu ja jv ka kg ki kj kk kl km kn ko kr ks ku kv kw ky la lb lg li ln lo lt lu lv mg mh mi mk ml mn mr ms mt my na nb nd ne ng nl nn no nr nv ny oc oj om or os pa pi pl ps pt qu rm rn ro ru rw sa sc sd se sg si sk sl sm sn so sq sr ss st su sv sw ta te tg th ti tk tl tn to tr ts tt tw ty ug uk ur uz ve vi vo wa wo xh yi yo za zh zh-CN zh-TW zu".split(" ");
const targets=new Map();const list=document.querySelector("#target-list");for(const code of codes){const title=names.of(code);if(!title)continue;const option=document.createElement("option");option.value=title;option.label=code;list.append(option);targets.set(title.toLocaleLowerCase(),code);}
let activeURL;
function clear(){output.hidden=download.hidden=handoff.hidden=true;output.textContent="";handoff.value="";if(activeURL){URL.revokeObjectURL(activeURL);activeURL=undefined;}}
async function source(){const r=await fetch("text/agreement.en.txt");if(!r.ok)throw Error("source");return r.text();}
function fallback(language,text,showLimit=true){status.textContent=(showLimit?words[6]+" ":"")+words[12];handoff.value="Translate the whole agreement below into the target language. Preserve all headings, the nine clause numbers, approval order, unanimity, draft status and links. Do not omit or add obligations. Label the result as an AI-generated working translation, not an approved version.\n\nTarget language: "+language+"\n\n"+text;handoff.hidden=false;}
form.addEventListener("submit",async e=>{e.preventDefault();const language=input.value.trim();if(!language){status.textContent=words[9];input.focus();return;}
clear();status.textContent=words[7];const buttons=[...form.querySelectorAll("button")];buttons.forEach(x=>x.disabled=true);let instance;const wantsAI=e.submitter?.value==="browser";let text;
try{const id=targets.get(language.toLocaleLowerCase()) || (/^[a-z]{2,3}(?:-[a-z0-9]{2,8}){0,2}$/i.test(language)?language:null);
if(wantsAI&&id&&"Translator" in self){try{if(id.toLowerCase()!=="en")instance=await self.Translator.create({sourceLanguage:"en",targetLanguage:id});}catch{}}
try{text=await source();}catch{status.textContent=words[10];return;}
if(!wantsAI||!id||(!instance&&id.toLowerCase()!=="en")){fallback(language,text,wantsAI);return;}
try{const paragraphs=text.trim().split(/\n\n+/),translated=[];for(const part of paragraphs){const n=part.match(/^([1-9]\.\s+|-\s+)/);const prefix=n?.[0]||"";translated.push(prefix+(instance&& !/^https?:\/\//.test(part)?await instance.translate(part.slice(prefix.length)):part.slice(prefix.length)));}
const result=words[5]+"\n\n"+translated.join("\n\n")+"\n";
output.textContent=result;output.lang=id;output.dir="auto";output.hidden=false;activeURL=URL.createObjectURL(new Blob([result],{type:"text/plain;charset=utf-8"}));download.href=activeURL;download.hidden=false;status.textContent=words[5];}catch{fallback(language,text);}
}finally{instance?.destroy?.();buttons.forEach(x=>x.disabled=false);}});
})();