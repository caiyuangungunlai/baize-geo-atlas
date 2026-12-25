#!/usr/bin/env python3
"""地纪加入《山海经》系列：生成 data/shanhaijing.json、书章，并把文化层注入立体地球入口。"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent
# part, name, lon, lat, certainty, quote(B), myth(C), modern(A考证/未定说明)
S = [
# 五藏山经
("五藏山经·南山经","招摇之山",111,25.5,"诸说未定·示意","南山经之首曰鹊山。其首曰招摇之山，临于西海之上。","山多桂、多金玉；有兽狌狌，其状如禺而白耳，伏行人走，食之善走。","鹊山系位置历代说法不一，多置于今湘桂山地一带，未有定论；图上为示意落点。"),
("五藏山经·南山经","青丘之山",118.5,31.5,"诸说未定·示意","有兽焉，其状如狐而九尾，其音如婴儿，能食人；食者不蛊。","九尾狐出青丘，青丘之名自此成为祥瑞与狐仙文化的源头意象。","青丘地望有江淮、山东、海外诸说，不能确指；与海外东经青丘国互为映照。"),
("五藏山经·南山经","会稽之山",120.6,29.9,"较可对应","会稽之山，四方。其上多金玉，其下多砆石。勺水出焉，而南流注于湨。","大禹会诸侯于会稽的传说使此山成为华夏秩序初定的象征。","多对应今浙江绍兴会稽山一带，方位大体可合。"),
("五藏山经·西山经","华山",110.1,34.5,"较可对应","华山，冢也。其祠之礼：太牢。","五岳之西岳，沉香劈山、华山论剑等后世故事层层叠加。","即今陕西华阴华山，西山经所述山系走向与秦岭东段大体相应。"),
("五藏山经·西山经","昆仑之丘",88,36,"文化地标·山系可对应","昆仑之丘，是实惟帝之下都，神陆吾司之。","陆吾虎身九尾、人面虎爪，司天之九部与帝之囿时；昆仑为天帝在人间的都城。","今昆仑山脉为真实山系；神话昆仑与地理昆仑的对应是文化层叠加，非同一概念。"),
("五藏山经·西山经","玉山·西王母",82,35.5,"神话地理·示意","玉山，是西王母所居也。西王母其状如人，豹尾虎齿而善啸。","西王母掌天之厉及五残，后世演变为瑶池王母、长生与蟠桃的象征。","玉山地望未定，常附会昆仑山系西段；图上为示意落点。"),
("五藏山经·北山经","发鸠之山·精卫",112.8,36.2,"传说附会","炎帝之少女名曰女娃，女娃游于东海，溺而不返，故为精卫，常衔西山之木石，以堙于东海。","精卫填海：以微小之身对抗沧海，成为不屈意志的文化原型。","发鸠山多附会山西长治一带，属传说地理；精卫故事本身为神话叙事。"),
("五藏山经·东山经","泰山",117.1,36.25,"较可对应","泰山，其上多玉，其下多金。有兽焉，其状如豚而有珠，名曰狪狪。","五岳之首，封禅祭天之所；东岳主生死簿的后世信仰由此滋长。","即今山东泰山，东山经山系与山东丘陵大体相应。"),
("五藏山经·中山经","太室之山·嵩山",113,34.5,"较可对应","太室之山，其上有木焉，叶状如梨而赤理，名曰栯木。","中岳嵩山，少林、嵩阳书院与天地之中观念汇聚于此。","太室山为嵩山东峰，今河南登封一带，对应较明确。"),
("五藏山经·中山经","洞庭之山",112.8,29.4,"较可对应","洞庭之山，帝之二女居之，是常游于江渊。","娥皇女英、潇湘妃子传说，洞庭成为中国文人山水与离别意象的源头之一。","多指今湖南洞庭湖君山一带，江渊水势与湖区地貌相应。"),
("五藏山经·中山经","姑瑶之山·瑶草",111.5,31,"神话地理·示意","帝女死焉，其名曰女尸，化为瑶草，其叶胥成，其华黄，其实如菟丘，服之媚于人。","瑶草为神女化身，草木有灵、生命转化的古老想象。","地望未定，多附会长江中游山地；图上为示意落点。"),
# 海外经
("海外经·海外南经","羽民国",122,17,"神话地理·示意","羽民国在其东南，其为人长头，身生羽。","身生羽毛的异人国度，古人对南方远人的想象边界。","无现代对应；置于南海方向示意古人世界图式的南方极远。"),
("海外经·海外南经","贯胸国",108,11,"神话地理·示意","贯胸国在其东，其为人胸有窍。","胸有孔窍的异人，是《山海经》身体想象的极端样本。","无现代对应；为神话地理，不作族群考证。"),
("海外经·海外东经","青丘国·九尾狐",130.5,38,"神话地理·示意","青丘国在其北，其狐四足九尾。","九尾狐之国，与南山经青丘之山呼应，祥瑞降临的东方远国。","无确切对应；或与朝鲜半岛东北方向的远方想象有关，仅为推测。"),
("海外经·海外东经","汤谷·扶桑",145,34,"神话地理·示意","汤谷上有扶木，十日所浴，在黑齿北。","十日栖扶桑、羿射九日的太阳神话舞台，东方日出之地。","扶桑曾被附会日本列岛等说，皆无确证；图上置太平洋西岸示意。"),
("海外经·海外西经","轩辕之丘",85,42.5,"神话地理·示意","轩辕之丘，在其北，人面蛇身，尾交首上。","轩辕黄帝与人面蛇身形象相连，祖先神话的西部投影。","无现代对应；示意古人世界图式的西方。"),
("海外经·海外西经","白民之国·乘黄",96,48,"神话地理·示意","白民之国在龙鱼北，白身被发。有乘黄，其状如狐，其背上有角，乘之寿二千岁。","乘黄现则天下太平，长寿与祥瑞的异兽。","无现代对应；北方草原方向的远方想象。"),
("海外经·海外北经","钟山·烛龙",110,55,"神话地理·示意","钟山之神，名曰烛阴，视为昼，瞑为夜，吹为冬，呼为夏。","烛龙睁眼为昼、闭眼为夜，掌控昼夜四季的宇宙级神祇。","或与极北极昼极夜现象的想象有关，属解释性推测，非定论。"),
("海外经·海外北经","无启国",100,52,"神话地理·示意","无启之国在长股东，为人无启。","无后嗣之国，古人对生命繁衍边界的反向想象。","无现代对应；神话地理示意。"),
# 海内经
("海内经·海内南经","建木·都广之野",103,29,"神话地理·示意","有木，其状如牛，引之有皮，若缨黄蛇。其叶如罗，其实如栾，其木若蓲，名曰建木。","建木为天地之梯，众帝所自上下，连接人神两界的宇宙树。","都广之野有四川成都平原诸说，未有定论；图上为示意落点。"),
("海内经·海内南经","巴蛇",106.5,28,"神话地理·示意","巴蛇食象，三岁而出其骨，君子服之，无心腹之疾。","巴蛇吞象，西南山林巨蟒想象的夸张化。","巴地约今川东鄂西；巨蟒传说与南方蛇类生态或有影子，仅为推测。"),
("海内经·海内西经","昆仑虚·开明兽",86,37.2,"文化地标·示意","海内昆仑之虚，在西北，帝之下都。开明兽身大类虎而九首，皆人面，东向立昆仑上。","九首开明兽守昆仑门户，昆仑神话体系的守卫者。","与西山经昆仑之丘互文；神话昆仑不可与测绘坐标简单等同。"),
("海内经·海内北经","三青鸟·西王母取食",90,38.5,"神话地理·示意","西王母梯几而戴胜杖，其南有三青鸟，为西王母取食。","三青鸟为西王母信使，后世成为传递消息与祥瑞的意象。","无现代对应；附昆仑神话圈示意。"),
("海内经·海内北经","共工台·相柳",112,40,"神话地理·示意","共工之臣曰相柳氏，九首，以食于九山。相柳之所抵，厥为泽溪。","九首相柳所到之处成泽溪，洪水神话与治水叙事的反面。","或与黄河流域洪泛地貌的记忆有关，属解释性推测。"),
("海内经·海内经","不咸之山·长白",128,42,"较可对应","东北海之外，大荒之中，有山名曰不咸。","长白山天池、满族发祥传说与东北龙脉观念层层叠加。","不咸山多指今长白山一带，是山海经地名中对应较受认可者之一。"),
# 大荒经
("大荒经·大荒东经","汤谷·羲和浴日",150,32,"神话地理·示意","东海之外大壑，少昊之国。羲和者，帝俊之妻，生十日。","羲和御日、浴日于甘渊，太阳运行秩序的神话解释。","无现代对应；置东海之外示意日出极东。"),
("大荒经·大荒东经","应龙战蚩尤",118,36,"传说附会","蚩尤作兵伐黄帝，黄帝乃令应龙攻之冀州之野。应龙蓄水，蚩尤请风伯雨师，纵大风雨。","应龙、风伯、雨师、女魃同场，黄帝蚩尤之战的史诗化叙述。","冀州之野约黄河下游平原，属传说地理附会。"),
("大荒经·大荒南经","羲和之国",115,15,"神话地理·示意","东南海之外，甘水之间，有羲和之国。有女子名曰羲和，方浴日于甘渊。","日母羲和在南方甘渊浴日，太阳神话的南方版本。","无现代对应；南海方向示意。"),
("大荒经·大荒西经","寿麻之国",78,40,"神话地理·示意","寿麻之国，南岳也。有人名曰寿麻，正立无景，疾呼无响。","正立无影、疾呼无声，日月所不入的极西之国。","无现代对应；极西方向的神话边界。"),
("大荒经·大荒西经","女娲之肠",92,34,"神话地理·示意","有神十人，名曰女娲之肠，化为神，处栗广之野。","女娲化生十神，创世母神身体化宇宙的古老想象。","无现代对应；青藏高原方向示意，不作地望考证。"),
("大荒经·大荒北经","夸父·邓林",105,45,"神话地理·示意","夸父不量力，欲追日景，逮之于禺谷。渴欲得饮，赴饮河渭，河渭不足，将走大泽，未至，道渴而死。弃其杖，化为邓林。","夸父逐日，杖化桃林，人类挑战天行秩序的史诗原型。","河渭为黄河渭河，故事地理锚点在北方；邓林地望未定。"),
("大荒经·大荒北经","若木",125,50,"神话地理·示意","大荒之中，有衡石山、九阴山、泂野之山，上有赤树，青叶赤华，名曰若木。","若木为日落所入之树，与扶桑相对，构成太阳一日行程的两极。","无现代对应；极北方向示意。"),
]
sites=[]
for i,(part,name,lon,lat,cert,quote,myth,modern) in enumerate(S,1):
    sites.append({"id":f"shj{i:02d}","entity_id":f"GEO-SHJ-{i:06d}","part":part,"name":name,
                  "lon":lon,"lat":lat,"certainty":cert,"quote_B":quote,"myth_C":myth,"modern_A_or_unresolved":modern})
(ROOT/'data/shanhaijing.json').write_text(json.dumps(sites,ensure_ascii=False,indent=1))

# 书章
md=["# 《山海经》系列 · 全球文化史诗（地纪文化层）\n",
"《山海经》十八卷：五藏山经五、海外经四、海内经五、大荒经四。它既是先秦地理知识的汇编，也是神话、异兽、远国与物产的想象地图。地纪将其作为文化史诗层接入立体地球：山系地点可点开，异兽神话与现代地理对应分层呈现。\n",
"## 证据纪律\n- B 古籍文献：原文短引，注明篇名。\n- C 文化记录：异兽、神祇、远国与后世传说。\n- A 现代考证：仅在地望较可对应时给出；未定者明说未定。\n- 神话地理落点为示意坐标，不冒充测绘定位；禁止把异兽远国当作已证实的生物与族群。\n",
"## 五大部分\n- 五藏山经：南、西、北、东、中五方山系，山川物产与祭祀的秩序。\n- 海外经：四方远国异人，古人世界图式的边界想象。\n- 海内经：昆仑、建木、巴蛇、相柳，文明中心的神话地理。\n- 大荒经：羲和、夸父、女娲、应龙，创世与英雄的史诗篇章。\n",
"## 地点档案（32处）\n"]
for x in sites:
    md.append(f"### {x['name']}（{x['part']} · {x['certainty']}）\n- B 原文：{x['quote_B']}\n- C 神话：{x['myth_C']}\n- A 考证：{x['modern_A_or_unresolved']}\n")
(ROOT/'book/volume-10/shanhaijing-series.md').write_text("\n".join(md))

# 注入入口
p=ROOT/'frontend/atlas/index.html'; s=p.read_text()
assert 'SHJ_SITES' not in s
js_sites=json.dumps([{k:x[k] for k in ('id','part','name','lon','lat','certainty','quote_B','myth_C','modern_A_or_unresolved')} for x in sites],ensure_ascii=False)
shj_js = """
/* ===== 《山海经》系列 · 全球文化史诗层 =====
   五藏山经 / 海外经 / 海内经 / 大荒经。B原文短引 / C异兽神话 / A现代考证分层；
   神话地理落点为示意坐标，不冒充测绘定位，异兽远国不作已证实生物与族群。 */
const SHJ_SITES=__SITES__;
function shjPlace(x){return {id:x.id,name:x.name,lon:x.lon,lat:x.lat,shj:x,
  meta:x.part+' · '+x.certainty,
  A:x.modern_A_or_unresolved,B:'《山海经·'+x.part.split('·')[1]+'》：「'+x.quote_B+'」',
  C:x.myth_C,D:'神话地理为文化象征与古人世界图式，非科学结论；示意落点不作地望定论。'};}
function shjHTML(pl){if(!pl.shj)return '';const x=pl.shj;
  return '<div class="commerce"><h4>🐉 山海经 · '+x.part+'</h4>'+
  '<p><b>地望状态：</b>'+x.certainty+'（图上落点为示意）</p>'+
  '<p class="note">原文为B级文献，异兽神话为C级文化记录，现代对应仅在较可对应时作A级考证；未定者明说未定。</p></div>';}
function showShj(x){
  selected=shjPlace(x);renderPlaceHead(selected);
  const pl=selected;
  document.getElementById('detail').innerHTML=shjHTML(pl)+
    '<div class="layer lB"><span class="tag tB">B 原文</span>'+pl.B+'</div>'+
    '<div class="layer lC"><span class="tag tC">C 神话异兽</span>'+pl.C+'</div>'+
    '<div class="layer lA"><span class="tag tA">A 现代对应考证</span>'+pl.A+'</div>'+
    '<div class="layer lD"><span class="tag tD">D 边界</span>'+pl.D+'</div>'+
    '<button class="bigbtn" id="shjEnter">⛰ 进入立体特写模型</button>'+
    '<button class="ghostbtn" id="shjChapter">📖 打开《山海经》专章</button>'+
    '<button class="ghostbtn" id="shjFly">🌍 转到此处看地球</button>';
  document.getElementById('shjEnter').addEventListener('click',()=>enterLocal(pl));
  document.getElementById('shjChapter').addEventListener('click',openShjChapter);
  document.getElementById('shjFly').addEventListener('click',()=>flyTo(x.lon,x.lat));
  showTab('detail');document.getElementById('panel').classList.remove('min');
}
const SHJ_HTML="<h2>《山海经》系列 · 全球文化史诗</h2>"+
"<blockquote>五藏山经记山川物产，海外经记远国异人，海内经记文明中心的神话地理，大荒经记创世与英雄。B原文 / C神话 / A考证分层，神话落点为示意。</blockquote>"+
"<h2>一部上古的世界图式</h2><p>《山海经》十八卷：五藏山经五、海外经四、海内经五、大荒经四。古人以山系为纲，把河流、矿物、草木、异兽、祭祀与远方国度编织成一张天地大网。它不是现代测绘地图，却是中华文明最早的全球想象——中心是昆仑与五方山系，四周是海外远国，极远处是大荒，羲和浴日、夸父逐日、女娲化生、应龙战蚩尤。</p>"+
"<h2>异兽与远国</h2><p>九尾狐出青丘，精卫衔石填海，烛龙睁眼为昼闭眼为夜，乘黄现则天下太平，羽民、贯胸、无启是身体想象的边界。异兽远国为C级文化记录，不作已证实的生物与族群；其价值在保存古人如何理解自然、远方与人自身。</p>"+
"<h2>与现代地理的对应</h2><p>华山、泰山、嵩山、洞庭、不咸（长白）等地望较可对应；招摇、青丘、玉山诸说未定；海外与大荒多为神话地理。地纪逐项标注，不强行对号入座——能证的证，不能证的留作想象的标本。</p>"+
"<h2>在地纪中的位置</h2><p>山海经层与十二卷互通：第二卷山川之纪考山系，第十卷山川灵秀记名山圣地与神话地理。点地球上紫色标记，即可进入每一处山海经地点的立体特写与详情。</p>";
function openShjChapter(){
  document.getElementById('readerTitle').textContent='《山海经》系列 · 全球文化史诗';
  document.getElementById('readerMeta').textContent='地纪文化层 · 五藏山经 / 海外经 / 海内经 / 大荒经 · B原文 C神话 A考证分层';
  document.getElementById('readerBody').innerHTML=SHJ_HTML+
    '<h2>三十二处地点（点开详情）</h2><div class="chips">'+
    SHJ_SITES.map(x=>'<button class="chip" data-shj="'+x.id+'">🐉 '+x.name+'</button>').join('')+'</div>';
  document.querySelectorAll('#readerBody .chip[data-shj]').forEach(el=>
    el.addEventListener('click',()=>{closeReader();
      const x=SHJ_SITES.find(y=>y.id===el.dataset.shj);flyTo(x.lon,x.lat);showShj(x);}));
  document.getElementById('reader').classList.add('open');
  document.getElementById('readerBody').scrollTop=0;
}
function renderShj(){
  const box=document.getElementById('shjView');
  const groups={};SHJ_SITES.forEach(x=>{const g=x.part.split('·')[0];(groups[g]=groups[g]||[]).push(x);});
  box.innerHTML='<p class="note">《山海经》全球文化史诗层：五藏山经、海外经、海内经、大荒经共32处。紫色标记在地球上，点开看原文、异兽神话与现代对应考证；神话落点为示意。</p>'+
    '<button class="bigbtn" id="shjOpenChapter">📖 打开《山海经》专章</button>'+
    Object.keys(groups).map(g=>'<h3 style="margin:14px 0 6px;color:#e8cd85;letter-spacing:.12em">'+g+'</h3>'+
      groups[g].map(x=>'<div class="place shjplace" data-shj="'+x.id+'"><h3>🐉 '+x.name+'</h3><div class="meta">'+x.part+' · '+x.certainty+'</div><div class="meta">'+x.myth_C+'</div></div>').join('')).join('');
  document.getElementById('shjOpenChapter').addEventListener('click',openShjChapter);
  box.querySelectorAll('.shjplace').forEach(el=>el.addEventListener('click',()=>{
    const x=SHJ_SITES.find(y=>y.id===el.dataset.shj);
    if(mode==='local')exitLocal();flyTo(x.lon,x.lat);showShj(x);}));
}
"""
shj_js=shj_js.replace('__SITES__',js_sites)
# 插入数据与函数：VOLUMES 之前
s=s.replace("/* ===== 《地纪》十二卷六十章", shj_js+"\n/* ===== 《地纪》十二卷六十章",1)
# CSS
s=s.replace(".pin.port label{color:#d8ffe9;border-color:rgba(99,214,154,.45)}",
".pin.port label{color:#d8ffe9;border-color:rgba(99,214,154,.45)}\n.pin.shj{width:10px;height:10px;margin:-5px 0 0 -5px;background:radial-gradient(circle at 35% 35%,#f3e8ff,#b06ba8 48%,#5e2a63);border-color:rgba(230,200,255,.95);box-shadow:0 0 0 3px rgba(176,107,168,.20),0 0 12px rgba(176,107,168,.8)}\n.pin.shj label{color:#f0dcff;border-color:rgba(176,107,168,.5)}",1)
# 按钮与页签
s=s.replace('<button data-layer="commerce" class="on">商业</button>',
'<button data-layer="commerce" class="on">商业</button>\n  <button data-layer="shj" class="on">山海经</button>',1)
s=s.replace('<button data-tab="detail">详情介绍</button>',
'<button data-tab="detail">详情介绍</button>\n    <button data-tab="shj">🐉 山海经</button>',1)
s=s.replace('<div id="detail"></div>','<div id="detail"></div>\n    <div id="shjView" style="display:none"></div>',1)
s=s.replace('<span>20 处地点档案</span>','<span>20 处地点档案</span><span>山海经 32 处</span>',1)
s=s.replace('placeholder="搜索山川、湖泊、国家、卷名…"','placeholder="搜索山川、湖泊、国家、卷名、山海经异兽…"',1)
s=s.replace('免费开放，可随意打赏。</p>','山海经层：B原文短引、C异兽神话、A现代对应考证分层，神话地理落点为示意坐标，不冒充测绘定位，异兽远国不作已证实生物与族群。免费开放，可随意打赏。</p>',1)
# 状态变量
s=s.replace('showCommerce=true;','showCommerce=true,showShj=true;',1)
# pins 构建与更新
s=s.replace("const pinsEl=document.getElementById('pins');let pinEls={},portEls=[];",
"const pinsEl=document.getElementById('pins');let pinEls={},portEls=[],shjEls=[];",1)
s=s.replace("pinsEl.innerHTML='';pinEls={};portEls=[];",
"pinsEl.innerHTML='';pinEls={};portEls=[];shjEls=[];",1)
s=s.replace("""  PORTS.forEach(pt=>{""",
"""  SHJ_SITES.forEach(x=>{
    const d=document.createElement('div');d.className='pin shj';d.dataset.id=x.id;
    d.innerHTML='<label>🐉 '+x.name+'<small>'+x.part+'</small></label>';
    d.addEventListener('click',ev=>{ev.stopPropagation();showShj(x);});
    pinsEl.appendChild(d);shjEls.push({el:d,site:x});
  });
  PORTS.forEach(pt=>{""",1)
s=s.replace("""  for(const it of portEls){""",
"""  for(const it of shjEls){
    if(!showShj){it.el.style.display='none';continue;}
    const pr=project(it.site.lon,it.site.lat,mvp,offY);
    if(pr.facing<0.20){it.el.style.display='none';continue;}
    it.el.style.display='flex';
    it.el.style.left=pr.sx+'px';it.el.style.top=pr.sy+'px';
    it.el.style.opacity=Math.min(1,(pr.facing-0.20)*3);
  }
  for(const it of portEls){""",1)
# showDetail 插入 shj 块
s=s.replace("document.getElementById('detail').innerHTML=geoHTML(pl)+",
"document.getElementById('detail').innerHTML=geoHTML(pl)+shjHTML(pl)+",1)
# showTab
s=s.replace("document.getElementById('detail').style.display=name==='detail'?'block':'none';",
"document.getElementById('detail').style.display=name==='detail'?'block':'none';\n  document.getElementById('shjView').style.display=name==='shj'?'block':'none';",1)
# 图层开关
s=s.replace("k==='commerce'?showCommerce:autoSpin",
"k==='commerce'?showCommerce:k==='shj'?showShj:autoSpin",1)
s=s.replace("if(k==='commerce')showCommerce=!showCommerce;",
"if(k==='commerce')showCommerce=!showCommerce;\n    if(k==='shj')showShj=!showShj;",1)
# 搜索
s=s.replace("const port=PORTS.find",
"const shjx=SHJ_SITES.find(x=>x.name.includes(q)||x.part.includes(q)||x.myth_C.includes(q)||x.quote_B.includes(q));\n  if(shjx){flyTo(shjx.lon,shjx.lat);showShj(shjx);return;}\n  const port=PORTS.find",1)
# 启动渲染
s=s.replace("buildPlaces();buildPins();buildGeoLabels();renderVolumes();",
"buildPlaces();buildPins();buildGeoLabels();renderVolumes();renderShj();",1)
p.write_text(s)
print('sites',len(sites),'html bytes',len(s.encode()))
