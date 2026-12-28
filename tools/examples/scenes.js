// Ten fictional layouts. Both variants are rendered from the same content.
function scene(id, en, fixed) {
  const T = (ru, english) => en ? english : ru;
  const rect = (x,y,w,h,style='',html='',tag='') =>
    '<div style="position:absolute;left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+'px;'+style+'" '+tag+'>'+html+'</div>';
  const type = (x,y,size,words,style='',weight=600,family='Onest') =>
    rect(x,y,'auto','auto','font:'+weight+' '+size+'px/1.05 '+family+';letter-spacing:-.04em;white-space:nowrap;'+style,words)
       .replace('autopx','auto').replace('autopx','auto');
  const box=(x,y,w,h)=>rect(x,y,w,h,'','','data-pin');
  const svg=(content)=>'<svg viewBox="0 0 720 464" style="position:absolute;inset:0;width:100%;height:100%">'+content+'</svg>';
  const row=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('');
  const dot=(x,y,r,c)=>rect(x-r,y-r,2*r,2*r,'border-radius:50%;background:'+c);
  const mono=(x,y,s,t,style='')=>type(x,y,s,t,'letter-spacing:.035em;'+style,500,"Liberation Mono");
  const rule=(y,c)=>rect(42,y,636,1,'background:'+c);
  const panel=(bg,color,content)=>'<section style="background:'+bg+';color:'+color+'">'+content+'</section>';
  const blue='#0745df', red='#ff6245', ink='#0b1730', cream='#fff4db';
  switch(id) {
  case 51: { // The screening starts after midnight.
    const night='#172067', lemon='#ffdb68';
    const stars=[[341,52,9],[443,138,4],[601,44,5],[650,122,10],[636,249,5],[390,204,7],[597,207,6],[395,92,3],[300,195,5],[466,37,5]];
    const star=(x,y,r)=>'<path fill="#fff3cd" transform="translate('+x+' '+y+') scale('+r/10+')" d="M0 -13Q1 -1 11 0Q1 1 0 13Q-1 1 -11 0Q-1 -1 0 -13"/>';
    const sky=svg(stars.map(v=>star(...v)).join('')+
      '<path fill="'+lemon+'" d="M538 51A102 102 0 1 0 626 184A88 88 0 0 1 538 51"/>'+
      '<path d="M0 308L112 275L199 291L345 240L467 270L720 193V464H0Z" fill="#404aca"/>'+
      '<path d="M0 322Q152 290 321 308T720 280V464H0Z" fill="#0b123d"/>'+
      row(7,i=>'<path d="M'+(346+i*33)+' '+(289-i*7)+'l15 -4" stroke="#fff1ce" stroke-width="2"/>')+
      '<g fill="#0b123d"><path d="M562 237l38 -12 29 18v74h-67Z M491 258h37v64h-37Z M653 251h44v55h-44Z"/>'+
      '<path d="M590 241V176l2 -14 2 14v65Z M671 250v-41l1 -9 2 9v41Z"/></g>'+
      row(3,i=>'<path stroke="#ffb452" stroke-width="7" stroke-dasharray="6 7" d="M574 '+(252+i*13)+'h42"/>'));
    return panel(night,cream,sky+
      mono(41,36,19,T('КИНО НА КРЫШЕ','ROOFTOP CINEMA'))+
      type(36,93,76,T('После<br>заката','After<br>sunset'),'line-height:.96',850)+
      type(40,351,61,'00:30','color:'+lemon,800)+
      type(256,351,34,fixed?T('24 августа','24 August'):T('23 августа','23 August'),'',750)+
      type(257,398,21,fixed?T('В ночь с 23 на 24  ·  крыша № 4','Night of 23–24  ·  Roof 4'):T('Крыша № 4','Roof 4'),'color:#c6cdef',450)+
      box(246,342,424,89));
  }
  case 52: { // Color is attached to a region, not a rank.
    const mint='#3ccfb3', peach='#ff845e', lemon='#f7d15c';
    const labels=[T('Юг','South'),T('Север','North'),T('Запад','West')];
    const colors=fixed?[peach,mint,lemon]:[mint,peach,lemon];
    return panel('#0f2a2a','#fcf8df',
      type(39,38,44,T('Заказы по регионам','Orders by region'),'',750)+
      row(3,i=>dot(53+i*172,130,10,[mint,peach,lemon][i])+type(76+i*172,117,25,[labels[1],labels[0],labels[2]][i],'',450))+
      rule(171,'#426461')+row(3,i=>{
        const y=201+80*i,w=[420,315,210][i];
        return type(42,y+10,29,labels[i])+
          rect(169,y,w,50,'background:'+colors[i]+';border-radius:1px')+
          type(185+w,y+8,31,['120','90','60'][i],'',700)+(i<2?box(162,y-6,w+14,62):'');
      }));
  }
  case 53: { // Keyboard navigation under a sticky footer.
    return panel('#dce6fa',ink,
      rect(99,0,522,464,'background:white;box-shadow:0 6px 26px #0e37761b')+
      type(134,24,34,T('Куда доставить?','Delivery address'),'',750)+
      type(136,82,20,T('Город','City'),'color:#536177')+
      rect(136,111,450,54,'border:2px solid #d5daea;border-radius:12px')+
      type(154,125,24,T('Нижний Новгород','Nizhny Novgorod'),'',450)+
      type(136,183,20,T('Улица и дом','Street and number'),'color:#536177')+
      rect(136,212,450,54,'border:2px solid #d5daea;border-radius:12px')+
      type(154,226,24,T('Верхняя, 14','14 Upper Street'),'',450)+
      rect(136,fixed?293:340,450,58,'border:3px solid '+blue+';border-radius:12px;outline:4px solid #e1e9ff')+
      type(154,fixed?310:357,23,T('Подъезд 2','Entrance 2'),'',500)+
      rect(99,374,522,90,'background:#fff;box-shadow:0 -4px 18px #13265424')+
      rect(136,390,450,56,'border-radius:12px;background:'+blue+';color:white;text-align:center;font:700 23px/56px Onest',T('Продолжить','Continue'))+
      box(130,332,462,56));
  }
  case 54: { // Compare peak season and off-season.
    const beige='#f4edd9', teal='#084b46';
    return panel(beige,teal,
      mono(40,34,19,T('КАФЕ У ПРИСТАНИ   /   ПЛАН СМЕН','PIER CAFÉ   /   SHIFT PLAN'))+
      type(37,87,45,fixed?T('Вторая касса нужна<br>только летом','A second checkout<br>only in summer'):T('Нам нужна<br>вторая касса','We need a<br>second checkout'),'line-height:1.04',820)+
      dot(608,129,53,'#ffb32a')+row(16,i=>rect(605,42,6,26,'background:#ffb32a;transform-origin:3px 87px;transform:rotate('+i*22.5+'deg)'))+
      rule(239,'#9bafa3')+
      type(40,261,23,T('В очереди в полдень, человек','Average queue at noon, people'),'',450)+
      row(2,i=>type(40,319+i*59,26,i?T('Сентябрь','September'):T('Июль','July'))+
        rect(220,317+i*59,i?63:378,34,'background:'+teal)+
        type(i?299:613,317+i*59,28,i?'2':'12'))+
      box(30,77,481,123));
  }
  case 55: { // Product identity in a series.
    const bg='#e8dfd3', wine='#792832';
    const vase=(x,large)=>'<g transform="translate('+x+' 0)"><ellipse cx="0" cy="301" rx="112" ry="12" fill="#cebfb0"/>'+
      '<path d="'+(large?'M-44 66H44L40 126Q145 170 77 292Q0 314 -77 292Q-145 170 -40 126Z':'M-30 130H30L26 162Q112 207 59 296Q0 310 -59 296Q-112 207 -26 162Z')+'" fill="'+(large?'#be533d':'#276388')+'"/>'+
      '<ellipse cy="'+(large?66:130)+'" rx="'+(large?44:30)+'" ry="7" fill="#462934"/>'+
      '<path d="M-78 220 Q-33 198 0 220T78 220M-74 238 Q-33 216 0 238T74 238" fill="none" stroke="#fddaa6" stroke-width="6"/>'+
      '<path d="M-52 188q-28 43 -3 73" fill="none" stroke="#fff4dd" opacity=".18" stroke-linecap="round" stroke-width="13"/></g>';
    return panel(bg,'#40272a',svg(vase(192,false)+vase(528,true))+
      type(37,23,27,T('Глина','Clay'),'font-style:italic;',600,"Liberation Serif")+
      mono(486,28,16,T('СЕРИЯ  /  БЕРЕГ','COAST  /  SERIES'))+
      row(2,i=>type(72+i*336,344,32,i?T('Ваза, 30 см','Vase, 30 cm'):T('Ваза, 20 см','Vase, 20 cm'),'',650)+
        mono(73+i*336,394,22,(fixed?(i?'BR–30':'BR–20'):(i?'BR–20':'BR–30')),'color:'+wine)+box(64+i*336,384,124,44)));
  }
  case 56: { // Seat selection with a mirrored plan.
    const lime='#d3ec5f';
    return panel('#241c37','#f9f1ff',
      type(38,32,41,T('Балкон   /   ряд 3','Balcony   /   row 3'),'',720)+
      type(480,42,23,T('Место  8','Seat  8'),'color:'+lime,650)+
      svg('<path d="M143 144Q360 99 577 144" fill="none" stroke="#a694cb" stroke-width="4"/>')+
      mono(323,154,17,T('СЦЕНА','STAGE'),'color:#d5c7f7')+
      row(30,i=>{
        let r=Math.floor(i/10),n=i%10,x=50+n*61+(n>=5?32:0), y=189+r*65, selected=r===2&&n===(fixed?7:2);
        return rect(x,y,46,49,'border-radius:16px 16px 9px 9px;background:'+(selected?lime:'#504168')+';color:'+(selected?'#201a33':'#fff')+';font:600 21px/50px Onest;text-align:center',n+1)
      })+box(164,312,62,64)+box(501,312,62,64));
  }
  case 57: { // Restore a filter on return.
    const forest='#144540', fog='#eef0e7';
    return panel(fog,forest,
      type(40,31,42,T('Лесные тропы','Forest trails'),'',750)+
      rect(42,102,636,66,'border:2px solid #7d9991;border-radius:35px;background:white')+
      dot(80,132,11,'#fff;border:3px solid '+forest)+rect(91,138,3,13,'background:'+forest+';transform:rotate(-42deg)')+
      type(114,122,24,fixed?T('Вдоль реки','Along the river'):T('Поиск маршрута','Search trails'),fixed?'':'color:#818e87',450)+
      type(42,201,23,fixed?T('Найдено 2 маршрута','2 matches'):T('Все 36 маршрутов','All 36 trails'),'color:#44655c')+
      row(2,i=>{
        const y=252+101*i;
        const names=fixed?[T('Вдоль реки на юг','Along the river south'),T('Вдоль реки к мосту','Along the river to the bridge')]:[T('Сосновый бор','Pine forest'),T('Озёрный круг','Lake loop')];
        return rule(y-11,'#bccdc5')+dot(77,y+36,32,i?'#ffcd79':'#bddac2')+
        svg('<path d="M57 '+(y+48)+'l14 -24 9 14 8 -11 10 21Z" fill="'+forest+'"/>')+
        type(130,y+19,27,names[i]) +type(566,y+23,22,(fixed?['4','9']:['5','7'])[i]+T(' км',' km'),'text-align:right');
      })+box(37,96,650,78));
  }
  case 58: { // The speaker notes still refer to the replaced case.
    return panel('#eee7df','#271d25',
      rect(35,26,650,257,'background:#482142;color:#fff4ea')+
      mono(66,55,18,T('ПИЛОТ  /  АПРЕЛЬ','PILOT  /  APRIL'),'color:#ffc6ab')+
      type(63,103,63,T('Томск','Tomsk'),'color:#fff4ea',850)+
      type(66,199,28,T('12 школ за месяц','12 schools in one month'),'color:#fff4ea',450)+
      row(12,i=>dot(503+(i%4)*40,105+Math.floor(i/4)*40,14,'#ffc091'))+
      type(40,313,20,T('Заметки докладчика','Speaker notes'),'color:#766771',550)+
      type(40,355,29,(fixed?T('В Томске','In Tomsk'):T('В Омске','In Omsk'))+T(' к концу апреля<br>подключились 12 школ.',', 12 schools had joined<br>by the end of April.'),'line-height:1.18',550)+
      box(32,347,524,88));
  }
  case 59: { // A reversed directional edge.
    const arrows=svg('<path d="M83 338 H236 Q271 338 271 303 V212 Q271 182 301 182 H627" stroke="#1255b3" stroke-width="22" fill="none"/>'+
      row(2,i=>'<path transform="translate('+(i?478:157)+' '+(i?182:338)+') rotate('+(i&&!fixed?180:0)+')" d="M-9 -19L11 0 -9 19" fill="none" stroke="#f16134" stroke-width="12"/>'));
    return panel('#fcf2d9',ink,
      type(38,31,41,T('Как пройти к парому','Walk to the ferry'),'',750)+
      row(6,i=>rect(35+i*132,103,2,330,'background:#e8dfc7'))+row(4,i=>rect(35,119+i*98,650,2,'background:#e8dfc7'))+
      arrows+row(3,i=>dot([83,271,627][i],[338,243,182][i],18,'#fff;border:7px solid '+ink))+
      type(39,382,27,T('Вокзал','Station'))+type(306,232,26,T('Мост','Bridge'))+type(560,119,26,T('Паром','Ferry'))+
      box(439,142,78,80));
  }
  case 60: { // The identifying motif is part of the series.
    const sleeve=(x,second)=>{
      const hue=second?'#d8b7fd':'#f6c355';
      const seal=dot(x+238,139,27,'#ff542b')+type(x+224,127,23,second?'02':'01','color:#14141b',800);
      return rect(x,89,287,287,'background:'+hue+';box-shadow:0 9px 18px #0001')+
        rect(x+34,137,219,206,'background:repeating-radial-gradient(ellipse at 50% 50%,#20192d 0 6px,transparent 7px 12px);border-radius:50%;transform:rotate('+(second?28:-28)+'deg) scaleX(.71)')+
        rect(x+127,140,32,197,'background:'+hue+';transform:rotate('+(second?28:-28)+'deg)')+
        type(x+15,104,27,T('ЭХО','ECHO'),'color:#20192d',850)+
        ((!second||fixed)?seal:'');
    };
    return panel('#202033','#f8f2ef',mono(48,35,19,T('ЗАПИСИ  /  ЖИВЫЕ СЕССИИ','RECORDS  /  LIVE SESSIONS'))+
      sleeve(48,false)+sleeve(384,true)+
      type(48,404,21,T('Первый выпуск','First release'),'',500)+
      type(384,404,21,T('Новая обложка','New cover'),'',500)+box(585,102,74,74));
  }
  default: throw Error('Unknown example');
  }
}
