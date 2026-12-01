(()=>{"use strict";
const video=document.getElementById("nail-art-video"),button=document.getElementById("nail-art-play");
if(!video||!button)return;
const labels={pl:["Obejrzyj film","Wczytywanie filmu","Spróbuj ponownie"],fr:["Voir la vidéo","Chargement de la vidéo","Réessayer"],en:["Watch video","Loading video","Try again"],nl:["Video bekijken","Video laden","Opnieuw proberen"]};
let loading=false,loaded=false,percent=0,failed=false;
function words(){return labels[document.documentElement.lang.slice(0,2)]||labels.pl;}
function update(){const l=words();button.textContent=loading?l[1]+"… "+percent+"%":failed?l[2]:l[0];}
new MutationObserver(update).observe(document.documentElement,{attributes:true,attributeFilter:["lang"]});
video.addEventListener("contextmenu",e=>e.preventDefault());
button.addEventListener("click",async()=>{
 if(loading)return;
 if(loaded){try{await video.play();button.hidden=true;}catch{}return;}
 loading=true;failed=false;button.disabled=true;update();
 const chunks=new Array(17);let next=0,done=0;
 try{
  async function worker(){while(next<17){const i=next++;const response=await fetch("videos/nail-art-part-"+String(i).padStart(2,"0")+".bin");if(!response.ok)throw Error("Video unavailable");chunks[i]=await response.arrayBuffer();done++;percent=Math.round(done/17*100);update();}}
  await Promise.all([worker(),worker(),worker()]);
  if(chunks.reduce((n,c)=>n+c.byteLength,0)!==49178584)throw Error("Incomplete video");
  video.src=URL.createObjectURL(new Blob(chunks,{type:"video/mp4"}));
  video.controls=true;loaded=true;loading=false;button.disabled=false;update();
  try{await video.play();button.hidden=true;}catch{button.hidden=false;}
 }catch{loading=false;failed=true;button.disabled=false;update();}
});
update();
})();
(()=>{"use strict";
const video=document.getElementById("christmas-nail-art-video"),button=document.getElementById("christmas-nail-art-play");
if(!video||!button)return;
const labels={pl:["Obejrzyj film","Wczytywanie filmu","Spróbuj ponownie"],fr:["Voir la vidéo","Chargement de la vidéo","Réessayer"],en:["Watch video","Loading video","Try again"],nl:["Video bekijken","Video laden","Opnieuw proberen"]};
let loading=false,failed=false;
function update(){const l=labels[document.documentElement.lang.slice(0,2)]||labels.pl;button.textContent=loading?l[1]+"…":failed?l[2]:l[0];}
new MutationObserver(update).observe(document.documentElement,{attributes:true,attributeFilter:["lang"]});
video.addEventListener("contextmenu",e=>e.preventDefault());
video.addEventListener("error",()=>{loading=false;failed=true;button.disabled=false;button.hidden=false;update();});
button.addEventListener("click",async()=>{
 if(loading)return;
 loading=true;failed=false;button.disabled=true;update();
 if(!video.getAttribute("src"))video.src=video.dataset.videoSrc;
 else if(video.error)video.load();
 video.controls=true;
 try{await video.play();button.hidden=true;}catch{failed=true;button.hidden=false;}
 finally{loading=false;button.disabled=false;update();}
});
video.addEventListener("play",()=>{document.querySelectorAll(".gallery-video video").forEach(other=>{if(other!==video)other.pause();});});
const earlier=document.getElementById("nail-art-video");
if(earlier)earlier.addEventListener("play",()=>video.pause());
update();
})();
