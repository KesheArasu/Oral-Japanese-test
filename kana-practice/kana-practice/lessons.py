import re
def expand(words):
    labels={'Word bank':{'all':'All words and phrases','hiragana':'Hiragana words','katakana':'Katakana words','mixed':'Mixed-script expressions','notes':'Original vocabulary'},
    'Single characters':{'hiraganaBasic':'Hiragana only','katakanaBasic':'Katakana only','basic':'Mixed kana'},
    '1 · Greetings':{'hello':'Greetings and replies','people':'People and titles','patterns':'Statements, negatives and questions'},
    '2 · Numbers':{'numbers':'Numbers','currency':'Yen amounts','ages':'Ages','counters':'Counters and quantities','ordinal':'Order and sequence'},
    '3 · Introducing yourself':{'intro':'Self-introduction','countries':'Countries and nationalities','languages':'Languages','hobbies':'Hobbies and interests'},
    '4 · Family':{'family':'My family','polite':'Other people’s families','jobs':'Jobs and occupations','talk':'Family conversations'},
    'Verbs and grammar':{'verbs':'Basic verbs','past':'Past tense','negative':'Negative verbs','pastneg':'Past negative','sentences':'Sentence building','particles':'Particles','examples':'Particles in context','grammar':'Question words and phrases'},
    'Notebook topics':{'extra':'Completed notebook entries','time':'Days and time','home':'Home and everyday objects','body':'Body and clothing','animals':'Animals and nature','school':'School and stationery','buildings':'Places and transport','fruits':'Fruit','meals':'Food and drinks','food':'Malaysian food','cities':'Cities and destinations','places':'States and regions','tech':'Media and technology'}}
    bank={w['japanese']:w for w in words if 'basic' not in w['categories']}
    def tag(w,k):
        if k not in w['categories']:w['categories'].append(k)
    def group(k,items):
        for item in items.split('|'):
            fields=item.split(':')
            j=fields[0]
            if j not in bank:
                _,r,e=fields
                script='mixed' if re.search('[ァ-ヶ]',j) and re.search('[ぁ-ゖ]',j) else 'katakana' if re.search('[ァ-ヶ]',j) else 'hiragana'
                bank[j]=dict(id=len(words),japanese=j,english=e,romaji=[r],categories=[],script=script)
                words.append(bank[j])
            tag(bank[j],k)
    group('hello','おはようございます:ohayou gozaimasu:Good morning|こんにちは:konnichiwa:Hello / good afternoon|こんばんは:konbanwa:Good evening|はじめまして:hajimemashite:Nice to meet you|さようなら:sayounara:Goodbye|じゃ、また:ja mata:See you later|おさきにしつれいします:osaki ni shitsurei shimasu:Excuse me for leaving first|おつかれさまでした:otsukaresama deshita:Thank you for your hard work|はい:hai:Yes|いいえ:iie:No|すみません:sumimasen:Excuse me / sorry|ありがとう:arigatou:Thank you|ありがとうございます:arigatou gozaimasu:Thank you very much|どういたしまして:dou itashimashite:You’re welcome|よろしくおねがいします:yoroshiku onegaishimasu:Pleased to meet you|どうぞよろしくおねがいします:douzo yoroshiku onegaishimasu:Polite introduction closing|おやすみなさい:oyasuminasai:Good night|おめでとうございます:omedetou gozaimasu:Congratulations|いってらっしゃい:itterasshai:Take care on your way out|いってきます:ittekimasu:I’m heading out|がんばってください:ganbatte kudasai:Do your best|またあいましょう:mata aimashou:Let’s meet again|おかえりなさい:okaerinasai:Welcome home|では、おわりましょう:dewa owarimashou:Let’s finish here')
    group('people','わたし:watashi:I / me|わたしたち|あなた:anata:You|みなさん:minasan:Everyone (polite)|みんな:minna:Everyone|あのひと:ano hito:That person|あのかた:ano kata:That person (polite)|かれ:kare:He / boyfriend|かのじょ:kanojo:She / girlfriend|おとしより:otoshiyori:Elderly person|おとこ:otoko:Man|おんな:onna:Woman|おとこのひと:otoko no hito:Man|おんなのひと:onna no hito:Woman|おとこのこ:otoko no ko:Boy|おんなのこ:onna no ko:Girl|ともだち:tomodachi:Friend|あかちゃん:akachan:Baby|こども:kodomo:Child / children|わかもの:wakamono:Young person|おとな:otona:Adult|さん:san:Polite name suffix / three|ちゃん:chan:Affectionate name suffix|くん:kun:Familiar name suffix|きゃく|おう:ou:King|おうさま:ousama:King (honorific)')
    group('patterns','です:desu:Polite copula|じゃないです:ja nai desu:Is not (conversational)|じゃありません:ja arimasen:Is not (polite)|ではありません:dewa arimasen:Is not (formal)|ですか:desu ka:Is it?|わたしはエンジニアです:watashi wa enjinia desu:I am an engineer|アリさんはがくせいじゃありません:ari san wa gakusei ja arimasen:Ali is not a student|マヤさんはアメリカじんですか:maya san wa amerika jin desu ka:Is Maya American?|いいえ、せんせいじゃありません:iie sensei ja arimasen:No, I am not a teacher|あのかたはどなたですか:ano kata wa donata desu ka:Who is that person?|ヌリンさんもかいしゃいんです:nurin san mo kaishain desu:Nurin is also a company employee')
    group('extra','やきそば:yakisoba:Japanese stir-fried noodles|やきめし:yakimeshi:Japanese fried rice|れんぽうちょっかつち|こうむいん:koumuin:Government employee|かいしゃいん:kaishain:Company employee|きょうし:kyoushi:Teacher|こうし:koushi:Lecturer|あめ:ame:Rain / candy|おう|おうさま|うんてん:unten:Driving|りょうり:ryouri:Cooking|くに:kuni:Country|べんきょう:benkyou:Study|たのしい:tanoshii:Fun / enjoyable|きらい:kirai:Dislike|りょうしん:ryoushin:Parents|おしごと:oshigoto:Job (polite)|しごと:shigoto:Work / job|はたらいて:hataraite:Work (te-form)|はたらいています:hataraite imasu:Working|こども|どくしょ:dokusho:Reading as a hobby|かくこと:kaku koto:Writing as an activity|います:imasu:Be present (living things)|しゃかいじん:shakaijin:Working adult|まだ:mada:Still / not yet|しゅうまつ:shuumatsu:Weekend|まいにち:mainichi:Every day|せんしゅう:senshuu:Last week|おととい:ototoi:Day before yesterday|あさって:asatte:Day after tomorrow|いえ:ie:House / home|ぎんこういん:ginkouin:Bank employee|りょう:ryou:Dormitory|レストラン:resutoran:Restaurant|パンや:pan ya:Bakery|マレーシア:mareeshia:Malaysia|テニス:tenisu:Tennis|デパート:depaato:Department store|アニメ:anime:Anime|カラオケ:karaoke:Karaoke|サッカー:sakkaa:Football|ハイキング:haikingu:Hiking|コスプレ:kosupure:Cosplay|ダイビング:daibingu:Diving|エンジニア:enjinia:Engineer|ビジネスマン:bijinesuman:Businessman|コンピューター:konpyuutaa:Computer|プログラマー:puroguramaa:Programmer|マレーシアプトラだいがく:mareeshia putora daigaku:Universiti Putra Malaysia')
    group('time','あさ|ひる|よる|きのう|きょう|あした|おととい|あさって|きょねん|まいにち|せんしゅう|しゅうまつ|とおか|よっか|いま:ima:Now|まいしゅう:maishuu:Every week|まだ|とけい')
    group('home','いえ|へや|だいどころ|まど|かぎ|かぐ|ふろ|ゆ|せっけん|にわ|せんぷうき|エアコン|ベッド|テーブル|おぼん|ちゃわん|ナイフ|にんぎょう|もの|それ|はいざら|たばこ|ガス|ピューター|カード|タイヤ')
    group('body','て|め|かお|ひげ|あたま|くつ|ぼうし|くつした|シャツ|ネクタイ|ユニホーム|ハンサム')
    group('animals','いぬ|ねこ|とら|うさぎ|さかな|えび|き|はな|ひ|けむり|かぜ|あめ|ふじさん|ジャングル')
    group('school','がくせい|りゅうがくせい|りゅうがく|べんきょう|じしょ|ほん|えんぴつ|え|にっき|ざっし|しんぶん|がっこう|だいがく|としょかん|りょう|ボールペン|メモ|ノート|セミナー|クレヨン|レポート|キャンパス|コピー|クイズ|ぎゃく')
    group('buildings','まち|みせ|きっさてん|びょういん|びよういん|こうじょう|かいしゃ|ゆうえんち|きっぷ|きって|くるま|バイク|タクシー|カヌー|ホテル|リゾート|レストラン|パンや|デパート|りょう|いえ|がっこう|だいがく|としょかん|ぎんこう:ginkou:Bank')
    group('tech','でんわ|でんぱ|テレビ:terebi:Television|ラジオ|ビデオ|パソコン|コンピューター|ニュース|ゲーム|デザイン|グループ|ヒーロー|ウルトラマン')
    group('fruits','りんご|ココナッツ:kokonattsu:Coconut')
    group('meals','たべもの|のみもの|すし|えび|みず|てんぷら|じゃがいも|きゅうり|ぎゅうにゅう|さかな|チリ|ツナ|ソース|ケーキ|ワイン|サラダ|ジュース|チョコレート|やきそば|やきめし|パン:pan:Bread|たまご:tamago:Egg')
    group('hobbies','しゅみ:shumi:Hobby|アニメ|カラオケ|テニス|すいえい:suiei:Swimming|まんが:manga:Comics|からて:karate:Karate|ジョギング|ゴルフ|りょうり|サッカー|どくしょ|つり:tsuri:Fishing|かいもの:kaimono:Shopping|ゲーム|ハイキング|ダンス|りょこう|コスプレ|ダイビング|バスケットボール|バドミントン|ギター|ドラマ:dorama:Drama|えいが|さんぽ|うた|かくこと|すき:suki:Like|きらい|たのしい')
    group('countries','くに|にほん:nihon:Japan|アメリカ:amerika:United States|ちゅうごく|マレーシア|かんこく:kankoku:South Korea|イギリス:igirisu:United Kingdom|シンガポール|インド:indo:India|イラン:iran:Iran|インドネシア|オランダ:oranda:Netherlands|ベトナム:betonamu:Vietnam|タイ|フィリピン|メキシコ:mekishiko:Mexico|ドイツ:doitsu:Germany|ロシア:roshia:Russia|カナダ:kanada:Canada|フランス:furansu:France|スペイン:supein:Spain|ブラジル:burajiru:Brazil|イタリア:itaria:Italy|ブルネイ|じん:jin:Nationality suffix|なにじん')
    for w in list(bank.values()):
        if 'countries' in w['categories'] and w['japanese'] not in ['くに','じん','なにじん']:
            group('countries',w['japanese']+'じん:'+w['romaji'][0]+' jin:Person from '+w['english'])
            if 'places' in w['categories']:w['categories'].remove('places')
    group('languages','にほんご:nihongo:Japanese|マレーご:mareego:Malay|えいご:eigo:English|ちゅうごくご:chuugokugo:Chinese|かんこくご:kankokugo:Korean|インドネシアご:indoneshiago:Indonesian|アラビアご:arabiago:Arabic|タイご:taigo:Thai|スペインご:supeingo:Spanish|ドイツご:doitsugo:German|オランダご:orandago:Dutch|ペルシアご:perushiago:Persian|ヒンディーご:hindiigo:Hindi|ロシアご:roshiago:Russian|タミルご:tamirugo:Tamil|できます:dekimasu:Can do|できません:dekimasen:Cannot do|すこし:sukoshi:A little|ぜんぜん:zenzen:Not at all (with negative)|あまり:amari:Not much (with negative)|べんきょうちゅうです:benkyouchuu desu:I’m studying it|なんご:nango:What language?')
    group('intro','はじめまして|なまえ|わたし|わたしたち|がくせい|しゅみ|マレーシアプトラだいがく|じこしょうかい:jikoshoukai:Self-introduction|わたしはがくせいです:watashi wa gakusei desu:I am a student|わたしたちはがくせいです:watashitachi wa gakusei desu:We are students|わたしはにじゅういっさいです:watashi wa nijuuissai desu:I am 21|かれはマレーシアじんです:kare wa mareeshiajin desu:He is Malaysian|かのじょはにほんじんです:kanojo wa nihonjin desu:She is Japanese|セランゴールからきました:serangooru kara kimashita:I came from Selangor|セレンダにすんでいます:serenda ni sunde imasu:I live in Serendah|わたしのしゅみはダンスです:watashi no shumi wa dansu desu:My hobby is dancing|かんこくごができます:kankokugo ga dekimasu:I can speak Korean|カジャンにすんでいます:kajan ni sunde imasu:I live in Kajang|ダンスがすきです:dansu ga suki desu:I like dancing|カラオケがすきです:karaoke ga suki desu:I like karaoke|すんでいます:sunde imasu:Live / reside|からきました:kara kimashita:Came from')
    group('family','かぞく|りょうしん|ちち:chichi:My father|はは:haha:My mother|あに:ani:My older brother|あね:ane:My older sister|おとうと:otouto:My younger brother|いもうと|きょうだい:kyoudai:Siblings|おっと:otto:My husband|つま:tsuma:My wife|こども|そふ:sofu:My grandfather|そぼ:sobo:My grandmother|います|いません:imasen:Not present (living things)')
    group('polite','ごかぞく:gokazoku:Your family|ごりょうしん:goryoushin:Your parents|おとうさん|おかあさん|おにいさん|おねえさん|おとうとさん:otoutosan:Your younger brother|いもうとさん:imoutosan:Your younger sister|おじいさん|おばあさん|おじさん:ojisan:Uncle|おばさん:obasan:Aunt|ごしゅじん:goshujin:Someone else’s husband|だんなさん:dannasan:Someone else’s husband|おくさん:okusan:Someone else’s wife|おこさん:okosan:Someone else’s child')
    group('jobs','しごと|おしごと|かいしゃいん|こうむいん|せんせい|きょうし|こうし|けんちくか:kenchikuka:Architect|かんごし:kangoshi:Nurse|けんきゅうしゃ:kenkyuusha:Researcher|ぎんこういん|たいしょくしゃ:taishokusha:Retiree|かいけいし:kaikeishi:Accountant|しゅふ|ビジネスマン|エンジニア|コンピューターエンジニア:konpyuutaa enjinia:Computer engineer|プログラマー|じむいん:jimuin:Administrative worker|いしゃ|しゃちょう|しゃかいじん|はたらいています|オーナー|めいし|うんてん')
    group('talk','ごかぞくはなんにんですか:gokazoku wa nannin desu ka:How many people are in your family?|わたしのかぞくはごにんです:watashi no kazoku wa gonin desu:There are five in my family|ちちとははとあねといもうととわたしです:chichi to haha to ane to imouto to watashi desu:My father, mother, older sister, younger sister and me|りょうしんのおしごとはなんですか:ryoushin no oshigoto wa nan desu ka:What do your parents do?|ちちはきょうしです:chichi wa kyoushi desu:My father is a teacher|はははしゅふです:haha wa shufu desu:My mother is a homemaker|どこではたらいていますか:doko de hataraite imasu ka:Where do you work?|ちちはびょういんではたらいています:chichi wa byouin de hataraite imasu:My father works in a hospital|かぞくとすんでいますか:kazoku to sunde imasu ka:Do you live with family?|どこにすんでいますか:doko ni sunde imasu ka:Where do you live?|きょうだいがいますか:kyoudai ga imasu ka:Do you have siblings?|あねとおとうとがいます:ane to otouto ga imasu:I have an older sister and younger brother|あねがふたりいます:ane ga futari imasu:I have two older sisters|おとうさんはおいくつですか:otousan wa oikutsu desu ka:How old is your father?|ええと:eeto:Let me think')
    group('grammar','なんさい:nansai:How old?|おいくつ:oikutsu:How old (polite)?|いくつ|なんご|どこ:doko:Where?|だれ:dare:Who?|どなた:donata:Who (polite)?|なに:nani:What?|なん:nan:What (before desu)?|いつ:itsu:When?|どんな:donna:What kind of?|なんですか:nan desu ka:What is it?|しゅみはなんですか:shumi wa nan desu ka:What is your hobby?')
    group('particles','は|が:ga:Subject / ability marker|も|と:to:And / with|の|を|に:ni:Destination or location / two|で:de:Place of action / means|から:kara:From|か:ka:Question marker')
    for j in ['は','も','の']:bank[j]['categories'].remove('grammar')
    group('examples','ミラさんがきました:mira san ga kimashita:Mira came|あめがふりました:ame ga furimashita:It rained|わたしはりょうりができます:watashi wa ryouri ga dekimasu:I can cook|うんてんもできます:unten mo dekimasu:I can drive too|パンとたまごがすきです:pan to tamago ga suki desu:I like bread and eggs|きのうともだちとえいがをみました:kinou tomodachi to eiga o mimashita:I watched a film with a friend yesterday|わたしのくにはマレーシアです:watashi no kuni wa mareeshia desu:My country is Malaysia|みずをのみます:mizu o nomimasu:I drink water|だいがくでべんきょうします:daigaku de benkyou shimasu:I study at university|ともだちとすんでいます:tomodachi to sunde imasu:I live with a friend|マレーごをはなしますか:mareego o hanashimasu ka:Do you speak Malay?|えいごでなんですか:eigo de nan desu ka:What is it in English?')
    group('verbs','どうし:doushi:Verb|よんでいます:yonde imasu:Reading now|かいています:kaite imasu:Writing now|はたらいて|はたらいています|います|できます|すんでいます|はなします:hanashimasu:Speak|ます:masu:Polite non-past ending')
    for row in 'たべ tabe eat ate|のみ nomi drink drank|いき iki go went|き ki come came|かえり kaeri return returned|べんきょうし benkyoushi study studied|み mi watch watched|やすみ yasumi rest rested|ね ne sleep slept|よみ yomi read read|かき kaki write wrote|はたらき hataraki work worked'.split('|'):
        j,r,v,p=row.split()
        for k,t,u,e in [('verbs','ます','masu','To '+v),('past','ました','mashita','I '+p),('negative','ません','masen','I do not '+v),('pastneg','ませんでした','masen deshita','I did not '+v)]:
            group(k,j+t+':'+r+u+':'+e)
    group('past','ました:mashita:Polite past ending')
    group('negative','ません:masen:Polite negative ending')
    group('pastneg','ませんでした:masen deshita:Polite past negative ending')
    group('sentences','わたしはまいにちにほんごをべんきょうします:watashi wa mainichi nihongo o benkyou shimasu:I study Japanese every day|きのうにほんごをべんきょうしました:kinou nihongo o benkyou shimashita:I studied Japanese yesterday|きょうはにほんごをべんきょうしません:kyou wa nihongo o benkyou shimasen:I won’t study Japanese today|きのうにほんごをべんきょうしませんでした:kinou nihongo o benkyou shimasen deshita:I didn’t study Japanese yesterday|まいしゅうともだちとえいがをみます:maishuu tomodachi to eiga o mimasu:I watch a film with a friend every week|どくしょはあまりすきじゃありません:dokusho wa amari suki ja arimasen:I don’t like reading very much|すこしできます:sukoshi dekimasu:I can do it a little|ぜんぜんできません:zenzen dekimasen:I cannot do it at all')
    group('numbers','し:shi:4 (alternate reading)|しち:shichi:7 (alternate reading)|く:ku:9 (alternate reading)|よんひゃく:yonhyaku:400|ごひゃく:gohyaku:500|ななひゃく:nanahyaku:700|きゅうひゃく:kyuuhyaku:900|にせん:nisen:2,000|よんせん:yonsen:4,000|ごせん:gosen:5,000|ろくせん:rokusen:6,000|ななせん:nanasen:7,000|きゅうせん:kyuusen:9,000|ごまん:goman:50,000|じゅうまん:juuman:100,000|ひゃくまん:hyakuman:1,000,000')
    group('currency','えん:en:Yen')
    group('counters','つ:tsu:General counter|こ:ko:Small objects|ほん|さつ:satsu:Books and volumes|ひき:hiki:Small animals|とう:tou:Large animals|なんにん|なんこ:nanko:How many small objects?|なんさつ:nansatsu:How many books?|なんぼん:nanbon:How many long objects?|なんまい:nanmai:How many flat items?|なんだい:nandai:How many machines?|いっぴき:ippiki:One small animal|しちにん:shichinin:Seven people|はちこ:hachiko:Eight small objects')
    group('ordinal','だいいち:daiichi:First|だいに:daini:Second|だいさん:daisan:Third|いちばんめ:ichibanme:First in order|いっかいめ:ikkaime:First time|さんにんめ:sanninme:Third person|め|だい')
    group('ages','なんさい|おいくつ|じっさい:jissai:10 years old (alternative)|にじゅっさい:nijussai:20 years old|にじっさい:nijissai:20 years old (alternative)|にじゅういっさい:nijuuissai:21 years old|にじゅうにさい:nijuunisai:22 years old|にじゅうよんさい:nijuuyonsai:24 years old|じゅうきゅうさい:juukyuusai:19 years old|よんじゅうはっさい:yonjuuhassai:48 years old|ごじゅうにさい:gojuunisai:52 years old')
    for suffix,rom,unit,changes in [('にん','nin','people',{4:('よ','yo')}),('まい','mai','flat items',{}),('だい','dai','machines',{}),('こ','ko','small objects',{}),('さつ','satsu','books',{}),('ほん','hon','long objects',{})]:
        for i,(j,r) in enumerate(zip('いち に さん よん ご ろく なな はち きゅう じゅう'.split(),'ichi ni san yon go roku nana hachi kyuu juu'.split()),1):
            if suffix=='にん' and i<3:continue
            j,r=changes.get(i,(j,r))
            if suffix in ['ほん','こ','さつ'] and (i in [1,8,10] or i==6 and suffix!='さつ'):
                j,r={1:('いっ','i'),6:('ろっ','ro'),8:('はっ','ha'),10:('じゅっ','ju')}[i]
                r+=('p' if suffix=='ほん' else rom[0])
            sj,sr=suffix,rom
            if suffix=='ほん':
                if i==3:sj,sr='ぼん','bon'
                elif i in [1,6,8,10]:sj,sr='ぽん','pon'
            group('counters',f'{j}{sj}:{r}{sr}:{i} × {unit}')
    for j,e in {'ほん':'Book / counter for long objects','め':'Eye / ordinal suffix','だい':'Machines and vehicles / ordinal prefix','に':'Two / particle for destination or location','バイク':'Motorcycle','さん':'Three / polite name suffix','チリ':'Chilli / Chile','ご':'Five / language suffix','かぜ':'Wind / a cold'}.items():bank[j]['english']=e
    for j in ('ミゴレン','ナシゴレン','じゅっさい'):
        bank[j]['romaji']=bank[j]['romaji'][:1]
        bank[j].pop('alternative',None)
    bank['は']['romaji']=['wa','ha']
    bank['を']['romaji']=['o','wo']
    group('counters','ななにん:nananin:Seven people|なんさい')
    group('languages','ご')
    group('family','いもうと')
    group('cities','ランカウィ:rankawi:Langkawi (alternate spelling)')
    group('intro','じこしょうかいをおねがいします:jikoshoukai o onegaishimasu:Please introduce yourself')
    bank['いっさつ']['english']='One book'
    bank['いっぽん']['english']='One long object'
    bank['いっこ']['english']='One small object'
    bank['いちまい']['english']='One flat item'
    bank['いちだい']['english']='One machine'
    group('hello','ただいま:tadaima:I’m back|あさ|ひる|よる')
    group('examples','にほんごのべんきょうはたのしいです:nihongo no benkyou wa tanoshii desu:Studying Japanese is fun')
    group('hobbies','よみます|かきます|よんでいます|かいています')
    group('talk','わたしのかぞくはろくにんです:watashi no kazoku wa rokunin desu:There are six people in my family|ちちとははとあねふたりとおとうととわたしです:chichi to haha to ane futari to otouto to watashi desu:My father, mother, two older sisters, younger brother and me|ちちはコンピューターエンジニアです:chichi wa konpyuutaa enjinia desu:My father is a computer engineer')
    group('sentences','マレーごをあまりはなしません:mareego o amari hanashimasen:I rarely speak Malay|わたしのしゅみはドラマとアニメです:watashi no shumi wa dorama to anime desu:My hobbies are dramas and anime|しゅみはどくしょですか:shumi wa dokusho desu ka:Is reading your hobby?')
    bank['にほん']['english']='Japan / two long objects'
    bank['にほん']['romaji']=['nihon']
    bank['ジョギング']['romaji']=['jogingu']
    group('particles','へ:e:Direction or destination (toward / to, pronounced e)')
    group('examples','がっこうへいきます:gakkou e ikimasu:I go to school')
    labels={'Test 2':{'test2':'Test 2 · Particles in sentences'},**labels}
    group('test2','わたしはがくせいです|わたしもがくせいです:watashi mo gakusei desu:I am also a student|わたしのほん:watashi no hon:My book|ともだちとすしをたべました:tomodachi to sushi o tabemashita:I ate sushi with a friend|りんごをたべます:ringo o tabemasu:I eat an apple|としょかんでべんきょうします:toshokan de benkyou shimasu:I study at the library|にほんへいきます:nihon e ikimasu:I go to Japan (direction)|にほんにいきます:nihon ni ikimasu:I go to Japan (destination)|とうきょうにすんでいます:toukyou ni sunde imasu:I live in Tokyo|にほんごができます:nihongo ga dekimasu:I can speak Japanese|がっこうへいきます|ちちとはは:chichi to haha:My father and mother')
    group('examples','アニメがすきです:anime ga suki desu:I like anime|ドアがあいています:doa ga aite imasu:The door is open|バスでがっこうへいきます:basu de gakkou e ikimasu:I go to school by bus')
    return labels
