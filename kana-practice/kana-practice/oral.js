(()=>{
'use strict';
const CARDS=__ORAL_DATA__;
const $=id=>document.getElementById(id);
const synth=window.speechSynthesis;
let deck=[],index=0,ratings={},token=0,utterance=null;
function stop(){token++;if(synth)synth.cancel();utterance=null;}
function speak(value,rate){
 stop();const current=token,status=$('oralAudioStatus');
 if(!synth||!window.SpeechSynthesisUtterance){status.textContent='Speech audio is unavailable in this browser. Try Chrome or Edge with a Japanese voice installed.';return;}
 const voices=synth.getVoices().filter(v=>/^ja(?:[-_]|$)/i.test(v.lang));
 if(!voices.length){status.textContent='No Japanese voice is available yet. Wait a moment and press Play question. If this persists, enable a Japanese speech voice in your device settings.';return;}
 utterance=new window.SpeechSynthesisUtterance(value);utterance.lang='ja-JP';utterance.voice=voices.find(v=>v.localService)||voices[0];utterance.rate=Number(rate);utterance.pitch=1;
 status.textContent='Preparing audio…';
 utterance.onstart=()=>{if(token===current)status.textContent='Playing Japanese audio…';};
 utterance.onend=()=>{if(token===current){status.textContent='Ready. Replay whenever you like.';utterance=null;}};
 utterance.onerror=()=>{if(token===current){status.textContent='Audio could not play. Press Play to try again, or check your Japanese speech voice.';utterance=null;}};
 try{synth.speak(utterance);}catch(e){status.textContent='Audio could not play. Please try again.';}
}
function mode(oral,quiz=false){
 $('quizPanel').hidden=!quiz;
 $('quizTab').className=quiz?'':'secondary';
 $('quizTab').setAttribute('aria-pressed',String(quiz));
 if(window.kanaPause)window.kanaPause();stop();$('oralAudioStatus').textContent='';
 $('writingPanel').hidden=oral||quiz;$('oralPanel').hidden=!oral;
 $('writingTab').setAttribute('aria-pressed',String(!oral&&!quiz));$('oralTab').setAttribute('aria-pressed',String(oral));
 $('writingTab').className=oral||quiz?'secondary':'';$('oralTab').className=oral?'':'secondary';
}
$('quizTab').onclick=()=>mode(false,true);$('writingTab').onclick=()=>mode(false);$('oralTab').onclick=()=>mode(true);
function toggle(button,panel,shown,hidden){const visible=$(panel).hidden;$(panel).hidden=!visible;$(button).textContent=visible?shown:hidden;$(button).setAttribute('aria-expanded',String(visible));}
$('oralShowJapanese').onclick=()=>toggle('oralShowJapanese','oralQuestionJapanese','Hide Japanese & romaji','Show Japanese & romaji');
$('oralShowMeaning').onclick=()=>toggle('oralShowMeaning','oralQuestionMeaning','Hide English meaning','Show English meaning');
function displayKana(){
 const c=deck[index];if(!c)return;
 for(const key of ['q','a']){
 const mode=$('kanaView').value;
 let v=mode==='original'?c[key]:c[key+'Kana'];
 if(mode==='h')v=v.replace(/[ァ-ヶ]/g,x=>String.fromCharCode(x.charCodeAt(0)-96));
 if(mode==='k')v=v.replace(/[ぁ-ゖ]/g,x=>String.fromCharCode(x.charCodeAt(0)+96));
 $('oral'+key.toUpperCase()).textContent=v;
 }}
 $('kanaView').onchange=displayKana;
 function render(){
 stop();const c=deck[index];$('oralSession').hidden=false;$('oralComplete').hidden=true;
 $('oralPosition').textContent=`Question ${index+1} of ${deck.length}`;$('oralCategoryLabel').textContent=c.category==='self'?'About me':'Family';$('oralProgress').style.width=`${(index+1)/deck.length*100}%`;
 for(const id of ['oralQuestionJapanese','oralQuestionMeaning','oralAnswer'])$(id).hidden=true;
 $('oralShowJapanese').textContent='Show Japanese & romaji';$('oralShowMeaning').textContent='Show English meaning';
 for(const id of ['oralShowJapanese','oralShowMeaning','oralReveal'])$(id).setAttribute('aria-expanded','false');
 $('oralReveal').hidden=false;$('oralQ').textContent=c.q;$('oralQR').textContent=c.qr;$('oralQuestionMeaning').textContent=c.qe;
 $('oralA').textContent=c.a;$('oralAR').textContent=c.ar;$('oralAE').textContent=c.ae;
 $('oralPrevious').disabled=index===0;$('oralNext').textContent=index===deck.length-1?'Finish round':'Next question';updateRating();displayKana();
 speak(c.q,$('oralRate').value);
}
function begin(cards){deck=[...cards];if($('oralOrder').value==='shuffle')for(let i=deck.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[deck[i],deck[j]]=[deck[j],deck[i]];}index=0;ratings={};render();}
$('oralStart').onclick=()=>begin(CARDS.filter(c=>$('oralCategory').value==='all'||c.category===$('oralCategory').value));
$('oralRestart').onclick=()=>$('oralStart').click();
$('oralPlay').onclick=()=>speak(deck[index].q,$('oralRate').value);$('oralSlow').onclick=()=>speak(deck[index].q,0.65);
$('oralPlayAnswer').onclick=()=>speak(deck[index].a,$('oralRate').value);$('oralSlowAnswer').onclick=()=>speak(deck[index].a,0.65);
$('oralReveal').onclick=()=>{stop();$('oralAudioStatus').textContent='Compare your answer, then listen to the model.';$('oralAnswer').hidden=false;$('oralReveal').hidden=true;$('oralReveal').setAttribute('aria-expanded','true');$('oralPlayAnswer').focus();};
function updateRating(){$('oralGood').setAttribute('aria-pressed',String(ratings[deck[index].id]==='good'));$('oralAgain').setAttribute('aria-pressed',String(ratings[deck[index].id]==='again'));}
$('oralGood').onclick=()=>{ratings[deck[index].id]='good';updateRating();};$('oralAgain').onclick=()=>{ratings[deck[index].id]='again';updateRating();};
$('oralPrevious').onclick=()=>{if(index>0){index--;render();}};
$('oralNext').onclick=()=>{if(index<deck.length-1){index++;render();return;}stop();$('oralAudioStatus').textContent='';$('oralSession').hidden=true;$('oralComplete').hidden=false;const good=Object.values(ratings).filter(v=>v==='good').length,again=Object.values(ratings).filter(v=>v==='again').length;$('oralSummary').textContent=`${deck.length} questions · ${good} marked “Got it” · ${again} to practise again · ${deck.length-good-again} unmarked`;$('oralRetry').hidden=!again;};
$('oralRetry').onclick=()=>{const missed=deck.filter(c=>ratings[c.id]==='again');if(missed.length)begin(missed);};
document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();});
if(synth){synth.getVoices();synth.addEventListener?.('voiceschanged',()=>{if(synth.getVoices().some(v=>/^ja(?:[-_]|$)/i.test(v.lang))&&$('oralAudioStatus').textContent.startsWith('No Japanese'))$('oralAudioStatus').textContent='Japanese voice is ready. Press Play question.';});}
})();
