(()=>{
const topics={}, add=(name,list)=>{if(list.length)topics[name]=list;return list};
const card=(kind,prompt,answer,info='',choices=null)=>({kind,prompt,answers:[answer].flat(),info,choices});
const lines=s=>s.trim().split('\n').map(l=>l.split('|'));
const tr=add('English → Japanese',lines(`
I am a teacher.|わたしは きょうしです。|watashi wa kyoushi desu|kyoushi desu|watashi wa sensei desu|sensei desu
My hobby is soccer.|わたしの しゅみは サッカーです。|watashi no shumi wa sakkaa desu|shumi wa sakkaa desu
I am 18 years old.|わたしは じゅうはっさいです。|watashi wa juuhassai desu|juuhassai desu
Good evening.|こんばんは。|konbanwa
Thank you.|ありがとう。|arigatou|arigatou gozaimasu
I am a Malaysian.|わたしは マレーシアじんです。|watashi wa mareeshiajin desu|mareeshiajin desu
I am a student.|わたしは がくせいです。|watashi wa gakusei desu|gakusei desu
Good morning.|おはようございます。|ohayou gozaimasu|ohayou
I drink coffee.|わたしは コーヒーを のみます。|watashi wa koohii o nomimasu|koohii o nomimasu
I watched a movie yesterday.|きのう えいがを みました。|kinou eiga o mimashita|watashi wa kinou eiga o mimashita|kinou watashi wa eiga o mimashita
I study with my friend.|ともだちと べんきょうします。|tomodachi to benkyou shimasu|watashi wa tomodachi to benkyou shimasu
I did not go home yesterday.|きのう いえへ かえりませんでした。|kinou ie e kaerimasen deshita|kinou ie ni kaerimasen deshita|kinou uchi e kaerimasen deshita|kinou uchi ni kaerimasen deshita
`).map(([p,j,...a])=>card('Translate into Japanese',p,a,j)));
const particles=lines(`
ミミさん（ ）おにいさん（ ）なまえは アフィフです。|no no|の … の links Mimi to her older brother and him to his name.
わたしは UPM（ ）べんきょうします。|de|で marks where I study.
アイシャさん（ ）ぎんこういんです。|wa|は marks Aisha as the topic. She is a bank employee.
わたしは えいご（ ）できます。にほんご（ ）できます。|ga mo|が marks ability. も adds Japanese too.
まいにち バイク（ ）がっこうへ いきます。|de|で marks transport. I go to school by motorcycle every day.
がっこう（ ）いきます。|e/ni/he|へ is pronounced e. に also marks the destination.
にほん（ ）きました。|ni/e/he|I came to Japan. に and へ both work.
いえ（ ）かえります。|e/ni/he|I return home. へ points towards home.
カジャン（ ）すんでいます。|ni|に marks where I live.
ともだち（ ）えいがを みます。|to|と means with a friend.
パン（ ）たべます。|o/wo|を marks the thing eaten.
コーヒー（ ）のみます。|o/wo|を marks the drink.
としょかん（ ）ほんを よみます。|de|で marks the place of reading.
あに（ ）わたし|to|Use と to say my older brother and I.
わたし（ ）しゅみは ダンスです。|no|の connects me to my hobby.
にほんご（ ）できます。|ga|が marks what I can do.
`).map(([p,a,i])=>card('Fill the blanks in order',p,a.split('/'),i));
const pa=add('Particles · fill the blanks',particles.filter((_,i)=>i!==4));
const tf=lines(`
わたしは かぞくと クアラルンプールに すんでいません。|I live in Kuala Lumpur with my family.|False|sunde imasen means I do not live there.
わたしは あねが ひとり います。|I have one younger sister.|False|ane means older sister. Imouto means younger sister.
リーさんは にじゅうごさいです。|Lee is 25 years old.|True|nijuu go sai means 25 years old.
わたしの しゅみは サッカーです。|My hobby is soccer.|True|shumi means hobby and sakkaa means soccer.
わたしは ともだちと べんきょうします。|I study with my friend.|True|tomodachi to means with a friend.
きのう いえへ かえりませんでした。|I returned home yesterday.|False|kaerimasen deshita means did not return.
あした がっこうへ いきます。|I will go to school tomorrow.|True|ashita means tomorrow.
あには プログラマーです。|My younger brother is a programmer.|False|ani means older brother.
きのう えいがを みました。|I watched a movie yesterday.|True|mimashita is past positive.
まいにち コーヒーを のみません。|I drink coffee every day.|False|nomimasen is negative.
わたしも がくせいです。|I am also a student.|True|mo means also.
わたしは ちゅうごくごが できます。|I can speak Chinese.|True|chuugokugo means Chinese.
`).map(([j,p,a,i])=>card('Does the translation match?',j+'\n'+p,a,i,['True','False']));
const truth=add('True or false',tf.filter((_,i)=>i!==1));
const verbs=WORDS.filter(w=>w.categories.includes('verbs')&&/^To /.test(w.english)&&w.japanese.endsWith('ます'));
const forms=[];
for(const w of verbs){
 const root=w.romaji[0].replace(/masu$/,'');
 for(const [t,j,r] of lines(`
Non-past positive|ます|masu
Non-past negative|ません|masen
Past positive|ました|mashita
Past negative|ませんでした|masen deshita`))
 forms.push(card('Conjugate · '+t,w.english,root+r,w.japanese.slice(0,-2)+j+' · '+r));
}
add('Verbs · four tenses',forms);
const num=add('Numbers · spell in romaji',lines(`
18 years old|じゅうはっさい|juuhassai
100|ひゃく|hyaku
300|さんびゃく|sanbyaku
430|よんひゃくさんじゅう|yonhyaku sanjuu
600|ろっぴゃく|roppyaku
800|はっぴゃく|happyaku
1,000|せん|sen|issen
3,000|さんぜん|sanzen
8,000|はっせん|hassen
20 years old|はたち|hatachi
25 years old|にじゅうごさい|nijuugosai
42|よんじゅうに|yonjuuni
97|きゅうじゅうなな|kyuujuunana
215|にひゃくじゅうご|nihyakujuugo
365|さんびゃくろくじゅうご|sanbyaku rokujuugo
678|ろっぴゃくななじゅうはち|roppyaku nanajuuhachi
820|はっぴゃくにじゅう|happyaku nijuu
1,500|せんごひゃく|sen gohyaku|issen gohyaku
3,600|さんぜんろっぴゃく|sanzen roppyaku
8,300|はっせんさんびゃく|hassen sanbyaku
10,000|いちまん|ichiman
`).map(([p,j,...r])=>card('Spell the number',p,r,j)));
const read=w=>card('Read in romaji',w.japanese,w.romaji,w.english);
const bank=WORDS.filter(w=>!w.categories.includes('basic')&&!/がすき|が すき|^(います|あります)$|バイクで|バスで|ドアがあいています/.test(w.japanese));
if(!bank.some(w=>w.japanese==='ぶんぽう'))bank.push({japanese:'ぶんぽう',romaji:['bunpou'],english:'Grammar',categories:['grammar']});
add('Sentence building · type in order',lines(`
Yesterday I watched a movie at home with my older brother.|わたしは きのう あにと うちで えいがを みました。|watashi wa kinou ani to uchi de eiga o mimashita
I eat bread at home every day.|わたしは まいにち うちで パンを たべます。|watashi wa mainichi uchi de pan o tabemasu
Tomorrow I will go to school with my friend.|わたしは あした ともだちと がっこうへ いきます。|watashi wa ashita tomodachi to gakkou e ikimasu
My older brother and I study at the library.|あにと わたしは としょかんで べんきょうします。|ani to watashi wa toshokan de benkyou shimasu
I did not drink coffee yesterday.|わたしは きのう コーヒーを のみませんでした。|watashi wa kinou koohii o nomimasen deshita
`).map(([p,j,r])=>card('Reorder the chunks in romaji',p+'\n'+shuffle(j.split(' ')).join('  /  '),r,j)));
const vocab=add('Vocabulary · Japanese → romaji',bank.map(read));
const pool=bank.filter(w=>w.categories.some(k=>['time','family','jobs','hobbies','hello','languages','school','meals'].includes(k))&&w.english.length<35&&!w.english.includes('/'));
const take=(a,n)=>shuffle(a.slice()).slice(0,n);
const mc=add('Vocabulary · multiple choice',pool.map(w=>card('Choose the meaning',w.japanese,w.english,w.romaji[0],shuffle([w.english,...take([...new Set(pool.filter(v=>v.english!==w.english&&v.japanese!==w.japanese).map(v=>v.english))],3)]))));
for(const [k,title] of Object.entries({hello:'Greetings',people:'People and titles',intro:'Self-introduction',languages:'Languages',countries:'Countries',family:'My family',polite:'Family · polite terms',jobs:'Occupations',hobbies:'Hobbies',time:'Days and time',ages:'Ages',numbers:'Numbers',counters:'Counters',verbs:'Basic verbs',past:'Past tense',negative:'Negative verbs',pastneg:'Past negative',sentences:'Sentence building',examples:'Particles in context',grammar:'Question words',school:'School',buildings:'Places and transport',meals:'Food and drinks',home:'Everyday objects'}))
 add('Read · '+title,bank.filter(w=>w.categories.includes(k)).map(read));
const menu=$('qMenu'),play=$('qPlay'),select=$('qTopic');
for(const [name,a] of Object.entries(topics))text(select,'option',name+' · '+a.length).value=name;
select.value='Vocabulary · Japanese → romaji';
let deck,index,log,mock,missed=[];
function button(box,label,fn,cls='secondary'){
 const b=text(box,'button',label,cls);b.type='button';b.onclick=fn;return b
}
function back(){play.hidden=true;menu.hidden=false;window.scrollTo(0,0)}
function begin(list,exam=true){
 deck=list;index=0;log=[];mock=exam;menu.hidden=true;play.hidden=false;show()
}
$('qStart').onclick=()=>begin(take(topics[select.value],Number($('qCount').value)),false);
$('qSample').onclick=()=>begin([tr,particles,tf].flatMap(a=>a.slice(0,5)));
$('qMix').onclick=()=>begin([tr,pa,truth].flatMap(a=>take(a,5)));
$('qFour').onclick=()=>begin([mc,num,pa,truth].flatMap(a=>take(a,5)));
$('qRetry').onclick=()=>begin(missed,false);
function feedback(box,{q,value,ok}){
 const a=text(box,'div','','answer'+(ok?'':' wrong'));
 text(a,'div',ok?'Correct':'Your answer · '+(value||'Skipped'),'status');
 text(a,'strong',q.answers[0]);text(a,'div',q.info);
}
function finish(){
 missed=log.filter(l=>!l.ok).map(l=>l.q);
 $('qRetry').hidden=!missed.length;$('qRetry').textContent='Retry missed · '+missed.length;
 text(play,'div','Session complete','eyebrow');
 text(play,'h1',(deck.length-missed.length)+' / '+deck.length+' correct');
 for(const kind of new Set(deck.map(q=>q.kind))){
 const rows=log.filter(l=>l.q.kind===kind);
 text(play,'p',kind+' · '+rows.filter(l=>l.ok).length+' / '+rows.length)}
 const actions=text(play,'div','','actions');
 button(actions,'Choose topic',back);
 if(missed.length)button(actions,'Retry missed',()=>begin(missed,false),'');
 log.forEach((l,i)=>{const box=text(play,'div','','card');text(box,'strong',(i+1)+'. '+l.q.prompt).style.whiteSpace='pre-line';feedback(box,l)});
 button(play,'Back to Test 2',back);
}
function show(){
 play.replaceChildren();window.scrollTo(0,0);
 if(index===deck.length)return finish();
 const q=deck[index],row=text(play,'div','','row');
 text(row,'strong',(mock?'Section '+(1+Math.floor(index/5))+' · ':'')+(index+1)+' / '+deck.length);
 button(row,'End session',back,'link');
 text(text(play,'div','','progress'),'div','').style.width=(index+1)*100/deck.length+'%';
 const box=text(play,'form','','card');
 text(box,'div',q.kind,'eyebrow');
 text(box,'h2',q.prompt).style.whiteSpace='pre-line';
 let locked=false;
 function next(){index++;show()}
 function check(value){
 if(locked)return;locked=true;
 const ok=!!value&&q.answers.some(a=>q.choices?a===value:matchesRomaji(a,value)||matchesRomaji(a,value.replace(/\bwo\b/gi,'o')));
 const l={q,value,ok};log.push(l);
 if(mock)return next();
 box.querySelectorAll('input,button').forEach(b=>b.disabled=true);
 feedback(box,l);button(box,index===deck.length-1?'See results':'Next',next,'').focus()
 }
 if(q.choices){
 const choices=text(box,'div','','choices');
 for(const v of q.choices)button(choices,(v==='True'?'○ ':v==='False'?'× ':'')+v,()=>check(v));
 }else{
 text(box,'label','Your answer in romaji').htmlFor='qInput';
 const input=text(box,'input','');input.id='qInput';input.autocomplete='off';input.spellcheck=false;input.required=true;
 input.placeholder=q.prompt.split('（ ）').length>2?'Two particles, separated by a space':'Type romaji';
 if(!mock&&q.kind==='Fill the blanks in order'){
 const d=text(box,'details','');text(d,'summary','English hint');text(d,'p',['Mimi’s older brother’s name is Afif.','I study at UPM.','Aisha is a bank employee.','I can speak English and Japanese too.','I travel by motorcycle.','I go to school.','I came to Japan.','I go home.','I live in Kajang.','I watch a movie with a friend.','I eat bread.','I drink coffee.','I read a book at the library.','My older brother and I','My hobby is dancing.','I can speak Japanese.'][particles.indexOf(q)])}
 if(!mock&&q.kind==='Read in romaji'){
 const d=text(box,'details','');text(d,'summary','English hint');text(d,'p',q.info)}
 const actions=text(box,'div','','actions');
 button(actions,mock?'Skip':'Reveal answer',()=>check(''),'link');
 text(actions,'button',mock?(index===deck.length-1?'Finish':'Submit'):'Check answer').type='submit';
 box.onsubmit=e=>{e.preventDefault();if(input.value.trim())check(input.value.trim())};
 input.focus({preventScroll:true})
 }
}
})();

