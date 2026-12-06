(() => {
'use strict';
const BASE = document.currentScript && document.currentScript.src ? new URL('..', document.currentScript.src) : new URL('.', document.baseURI); // site root, from assets/
const ORIGIN = location.origin;
const url = p => new URL(p, BASE).href;
const cache = new Map();
const photoAliases = {
  '/_blob/97d72a176cb51fe2fab1ac2a844a11f9': 'assets/transport-open.webp',
  '/_blob/0c6fcc78e21c1c3e6ae0fd73dba1b26b': 'assets/transport-enclosed.webp',
  '/_blob/ed466ab984aa4e61949d9e3cfdbac0c1': 'assets/open-carrier.webp'
};
const stateNames = {AL:'Alabama',AZ:'Arizona',AR:'Arkansas',CA:'California',CO:'Colorado',CT:'Connecticut',DE:'Delaware',FL:'Florida',GA:'Georgia',ID:'Idaho',IL:'Illinois',IN:'Indiana',IA:'Iowa',KS:'Kansas',KY:'Kentucky',LA:'Louisiana',ME:'Maine',MD:'Maryland',MA:'Massachusetts',MI:'Michigan',MN:'Minnesota',MS:'Mississippi',MO:'Missouri',MT:'Montana',NE:'Nebraska',NV:'Nevada',NH:'New Hampshire',NJ:'New Jersey',NM:'New Mexico',NY:'New York',NC:'North Carolina',ND:'North Dakota',OH:'Ohio',OK:'Oklahoma',OR:'Oregon',PA:'Pennsylvania',RI:'Rhode Island',SC:'South Carolina',SD:'South Dakota',TN:'Tennessee',TX:'Texas',UT:'Utah',VT:'Vermont',VA:'Virginia',WA:'Washington',WV:'West Virginia',WI:'Wisconsin',WY:'Wyoming',DC:'Washington DC'};
function safeJSON(v){return JSON.stringify(v).replace(/</g,'\\u003c').replace(/\u2028/g,'\\u2028').replace(/\u2029/g,'\\u2029')}
function bytes(s){const bin=atob(s.trim());const b=new Uint8Array(bin.length);for(let i=0;i<b.length;i++)b[i]=bin.charCodeAt(i);return b}
async function unzip(b){return new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer())}
const decode=b=>new TextDecoder().decode(b);
async function load(name){
  if(!cache.has(name)){
    cache.set(name,(async()=>{
      const r=await fetch(url('handoff/'+name+'.b64'));
      if(!r.ok)throw new Error('Handoff component unavailable');
      const h=decode(await unzip(bytes(await r.text())));
      const wrapper=new DOMParser().parseFromString(h,'text/html');
      const read=t=>JSON.parse(wrapper.querySelector('script[type="__bundler/'+t+'"]').textContent);
      const manifest=read('manifest'), template=read('template'), resources=read('ext_resources');
      const mapped={};
      await Promise.all(Object.entries(manifest).map(async ([id,item])=>{
        let b=bytes(item.data);if(item.compressed)b=await unzip(b);
        mapped[id]=URL.createObjectURL(new Blob([b],{type:item.mime}));
      }));
      let html=template;
      for(const [id,v] of Object.entries(mapped))html=html.split(id).join(v);
      for(const [id,path] of Object.entries(photoAliases))html=html.split(id).join(url(path));
      html=html.split('#FB8120').join('#F26B1D').split('#fb8120').join('#F26B1D').split('rgba(251,129,32').join('rgba(242,107,29').split('#FF9440').join('#FF8F3F');
      return {html,resources:Object.fromEntries(resources.map(x=>[x.id,mapped[x.uuid]]))};
    })().catch(e=>{cache.delete(name);throw e}));
  }
  return cache.get(name);
}
function replace(source,needle,value){if(!source.includes(needle))throw new Error('Handoff integration anchor missing: '+needle.slice(0,55));return source.replace(needle,value)}
function commonStyle(doc,root,kind){
  const style=doc.createElement('style');
  style.textContent="@font-face{font-family:'Plus Jakarta Sans';src:url('"+url('assets/jakarta.woff2')+"') format('woff2');font-weight:200 800;font-style:normal;font-display:swap}@font-face{font-family:'Plus Jakarta Sans';src:url('"+url('assets/jakarta-italic.woff2')+"') format('woff2');font-weight:200 800;font-style:italic;font-display:swap}html,body{margin:0!important;padding:0!important;background:transparent!important;overflow:hidden}body,button,input{font-family:'Plus Jakarta Sans',Arial,sans-serif!important}button:focus-visible,a:focus-visible,input:focus-visible{outline:3px solid #FB8120;outline-offset:2px}";
  doc.head.append(style);
  if(kind!=='tracking')root.style.background='transparent';
}
function quotePatch(src,d){
  src=replace(src,"var a = ptSt(s.fromV) || 'KY', b = ptSt(s.toV) || 'TX'; if (a === b) b = a === 'TX' ? 'OK' : 'TX';","var a = window.__ptData.origin, b = window.__ptData.destination;");
  src=replace(src,"var miles = Math.round(R.len * 3.2 / 10) * 10;","var miles = window.__ptData.miles;");
  src=replace(src,"var v = PT_V.filter(function (x) { return x[0] === s.veh; })[0];","var v = (PT_V.filter(function (x) { return x[0] === s.veh; })[0] || PT_V[0]).slice(); v[1] = window.__ptData.vehicle;");
  src=replace(src,"(Math.round(((190 + miles * rate) * v[5] * PT_CARR[k][1] + adj) / 5) * 5) * (s.ret ? 2 : 1)","Math.round((window.__ptData.price * PT_CARR[k][1] + adj * (s.ret ? 2 : 1)) / 5) * 5");
  const initial="this.state = { step: -1, fromV: 'Morehead, KY 40351', toV: 'Gatesville, TX 76596', veh: 'mid', vehOpen: false, pIdx: 0, ret: true, carrier: 'open', runs: '', when: '', calc: 0, name: '', phone: '', email: '', err: false, tipOn: true };";
  src=replace(src,initial,"this.state = Object.assign({ step: 0, fromV: window.__ptData.from, toV: window.__ptData.to, veh: window.__ptData.vehKey, vehOpen: false, pIdx: 0, ret: window.__ptData.roundTrip, carrier: window.__ptData.carrier || 'open', runs: '', when: '', calc: 0, name: '', phone: '', email: '', err: false, tipOn: true }, window.__ptData.saved || {}); this.state.step = Math.min(this.state.step, 3);");
  src=replace(src,"this.qv = setInterval(function () { self.poke(); }, 9000);","this.qv = setInterval(function () { self.poke(); }, 9000); this.poke();");
  const save="parent.postMessage({patmosHandoff:'quote-close', saved:{step:Math.min(self.state.step,3),runs:self.state.runs,when:self.state.when,carrier:self.state.carrier}},window.__ptOrigin);";
  src=replace(src,"closeFlow: function () { self.timers.forEach(clearTimeout); self.setState({ step: -1 }); },","closeFlow: function () { self.timers.forEach(clearTimeout); "+save+" },");
  src=replace(src,"restart: function () { self.setState({ name: '', phone: '', email: '', runs: '', when: '' }); self.go(-1); },","restart: function () { parent.postMessage({patmosHandoff:'quote-close',finished:true},window.__ptOrigin); },");
  src=src.split("PT_DATES[s.pIdx]").join("(window.__ptData.pickupLabel || 'Flexible pickup')");
  src=src.replace("returnTxt: s.ret ? 'Thu, Dec 17' : 'Optional'","returnTxt: s.ret ? (window.__ptData.returnLabel || 'Return date flexible') : 'Optional'");
  src=replace(src,"var emailOk = /.+@.+\\..+/.test(s.email);","var emailOk = /.+@.+\\..+/.test(s.email); var phoneOk = /^(?:1)?[2-9]\\d{2}[2-9]\\d{6}$/.test(s.phone.replace(/\\D/g,'')); var contactOk = !!s.name.trim() && phoneOk && emailOk;");
  src=src.split("s.phone.length < 7").join("!phoneOk");
  src=replace(src,"s5: st === 5, s6: st === 6","s5: st === 5 && contactOk, s6: st === 6 && contactOk");
  src=replace(src,"price: T.price, carrierName:","price: st >= 5 && contactOk ? T.price : '', carrierName:");
  src=replace(src,"p: T.money(T.priceOf(c[0]))","p: st >= 5 && contactOk ? T.money(T.priceOf(c[0])) : ''");
  src=src.split("!s.name").join("!s.name.trim()");
  src=src.replace("'Request sent to your coordinator'","'Checking your shipment details'").replace("'Holding a spot on a ' + T.carrierName.toLowerCase() + ' carrier'","'Comparing ' + T.carrierName.toLowerCase() + ' carrier estimates'").replace("'Applying this week’s best rate'","'Calculating your estimated rate'");
  src=src.replace("Price by text + email. No spam calls.","Estimate only — your details are not sent yet.").replace("Fill in all three so we can send your price.","Enter a valid name, phone number and email.").replace("Reserve my spot — free","Finish estimate — free").replace("Price locked for 7 days!","Your estimate is ready!").replace("Booking your truck…","Calculating your price…").replace("No spam. Duck\\u2019s honor.","One more step!");
  src=src.replace("Pickup in 24–48h.","Priority pickup, subject to availability.");
  src=src.replace("var PT_DUCK_P = [[262, 104, 116, 1, 'l'], [262, 104, 116, 1, 'l'], [262, 104, 116, 1, 'l'], [306, 74, 78, 1, 'l'], [262, 104, 116, 1, 'l'], [306, 74, 78, 1, 'l']];","var PT_DUCK_P = [[300, 150, 74, 1, 'l'], [300, 150, 74, 1, 'l'], [300, 150, 74, 1, 'l'], [318, 82, 56, 1, 'l'], [300, 150, 74, 1, 'l'], [318, 82, 56, 1, 'l']];");
  // The visitor already chose a date in the form, so step 2 asks where the car is instead of how soon.
  src=src.replace(/var PT_WHEN = \[[^\n]*?\];/,"var PT_WHEN = [['home', 'Residential', 'House, condo or apartment', 0], ['biz', 'Business', 'Office, dealer or body shop', 0], ['street', 'Street / nearby lot', 'Meet the driver curbside', 0], ['gate', 'Gated or base', 'HOA, campus or military', 0]];");
  src=src.replace("var PT_ICONS = {","var PT_ICONS = { home: 'M3 11 12 3l9 8M5 10v10h14V10M10 20v-6h4v6', biz: 'M4 21V4h11v17M15 9h5v12M8 8h3M8 12h3M8 16h3M2 21h20', street: 'M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11zM12 12a2 2 0 1 0 0-4 2 2 0 0 0 0 4z', gate: 'M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6zM9 12l2 2 4-4',");
  src=src.replace("var PT_LBL = ['Car', 'Timing',","var PT_LBL = ['Car', 'Pickup',");
  src=src.split("T.whenName + ' · ' + T.tripName").join("T.whenName + ' pickup · ' + T.tripName");
  return src;
}
function trackingPatch(src){
  src=replace(src,"var V = { x0: 30, y0: 170, w: 1083, h: 872 }, cardW = 820, cardH = 660,","var V = { x0: -5, y0: 10, w: 975, h: 780 }, cardW = 660, cardH = 528,");
  src=replace(src,"var T_LABELS = [","var T_LABELS = ['Seattle', 'Portland', 'San Francisco', 'Sacramento', 'Salt Lake City', 'Denver', 'Minneapolis', 'Chicago', 'Kansas City', 'St. Louis', 'Nashville', 'Charlotte', 'Washington', 'New York', 'Boston', 'Detroit', 'Boise', 'Billings', ");
  src=replace(src,"this.state = { p: 0, run: true };","this.state = { p: 0, run: true, from: window.__ptData.from || 'FL', to: window.__ptData.to || 'CA', miles: window.__ptData.miles || 2730 };");
  src=replace(src,"var self = this; this.iv = setInterval(function () { if (!self.state.run) return; var n = Math.min(1, self.state.p + 0.008); self.setState({ p: n, run: n < 1 }); }, 110);","var self = this; this.onRoute = function(e){if(e.source!==parent||e.origin!==window.__ptOrigin||e.data?.patmosHandoff!=='track-route')return;var d=e.data.route;if(!PT_C[d.from]||!PT_C[d.to]||d.from===d.to)return;self.setState({from:d.from,to:d.to,miles:d.miles||2730,p:0,run:true});self.endAt=0;};window.addEventListener('message',this.onRoute);this.iv=setInterval(function(){if(self.state.p>=1){if(!self.endAt)self.endAt=Date.now();if(Date.now()-self.endAt>=2500){self.endAt=0;self.setState({p:0,run:true});}return;}self.setState({p:Math.min(1,self.state.p+0.011),run:true});},110);");
  src=replace(src,"componentWillUnmount() { clearInterval(this.iv); }","componentWillUnmount() { clearInterval(this.iv); window.removeEventListener('message',this.onRoute); }");
  src=replace(src,"var self = this, p = this.state.p, R = ptRoute('FL', 'CA'), pt = R.at(p);","var self = this, p = this.state.p, a=this.state.from,b=this.state.to, fromCity=PT_CITYOF[a],toCity=PT_CITYOF[b],R = ptRoute(a,b), pt = R.at(p);");
  src=replace(src,"var ev = T_EVENTS.filter(function (e) { return p >= e[0]; });","var eventNear=function(f){var q=R.at(f);return PT_RN.reduce(function(best,n){var dist=Math.hypot(n[0]-q[0],n[1]-q[1]);return dist<best[0]?[dist,n]:best;},[Infinity,null])[1];};var ev=T_EVENTS.map(function(e,i){var x=e.slice();if(i===1)x[2]='Picked up in '+fromCity;if(i===2||i===3){var n=eventNear(e[0]);x[2]=(i===2?'GPS update: ':'Passing ')+n[2]+', '+n[3];}if(i===4)x[2]='Delivered in '+toCity;return x;}).filter(function(e){return p>=e[0];});");
  src=src.replace("g.ab === 'FL' || g.ab === 'CA'","g.ab === a || g.ab === b").replace("p >= 1 ? 'Los Angeles, CA' : p < 0.02 ? 'Miami, FL'","p >= 1 ? toCity+', '+b : p < 0.02 ? fromCity+', '+a").replace("(1 - p) * 2730","(1 - p) * this.state.miles").replace("p >= 1 ? 'Delivered in Los Angeles' : p < 0.03 ? 'Picking up in Miami' : 'On the way to L.A.'","p >= 1 ? 'Delivered in '+toCity : p < 0.03 ? 'Picking up in '+fromCity : 'On the way to '+toCity").replace("'Picked up in Miami', 'In transit', 'Delivered in L.A.'","'Picked up in '+fromCity, 'In transit', 'Delivered in '+toCity").replace("replay: function () { self.setState({ p: 0, run: true }); }","replay: function () { self.endAt=0; self.setState({ p: 0, run: true }); }");
  return src;
}
function promoPatch(src){
  src=replace(src,"this.state = { mode: 'none', ph: 0 };","this.state = { mode: window.__ptData.mode, ph: 0 };");
  src=replace(src,"this.t = setTimeout(function () { self.setState({ mode: 'open' }); }, 900);","this.t = null;");
  src=src.replace("this.props.fromState ?? 'FL'","window.__ptData.from || 'FL'").replace("this.props.toState ?? 'CA'","window.__ptData.to || 'CA'").replace("this.props.routeLine ?? 'Florida → California? Easy.'","window.__ptData.routeLine || 'Florida → California? Easy.'");
  src=src.replace("close: function () { self.setState({ mode: 'none' }); }","close: function () { parent.postMessage({patmosHandoff:'promo-close'},window.__ptOrigin); }").replace("hideQuack: function () { self.setState({ mode: 'none' }); }","hideQuack: function () { parent.postMessage({patmosHandoff:'promo-close'},window.__ptOrigin); }");
  return src;
}
async function prepare(name,data){
  const pack=await load(name);
  const doc=new DOMParser().parseFromString(pack.html,'text/html');
  const root=doc.querySelector('x-dc > div');
  const script=doc.querySelector('script[data-dc-script]');
  if(!root||!script)throw new Error('Invalid original handoff component');
  const kind=name.startsWith('quote')?'quote':name==='tracking'?'tracking':'promo';
  commonStyle(doc,root,kind);
  root.querySelectorAll('[style]').forEach(el=>{const st=el.getAttribute('style');if(/background:\s*(#F26B1D|linear-gradient\([^)]*#F26B1D)/.test(st)&&/(^|;)\s*color:\s*#0A2342/i.test(st))el.setAttribute('style',st.replace(/(^|;)(\s*)color:\s*#0A2342/i,'$1$2color: #FFFFFF'));});
  if(kind==='quote'){
    Array.from(root.children).filter(el=>el.getAttribute('value')!=='{{showModal}}').forEach(el=>el.remove());
    const carrierStep=root.querySelector('sc-if[value="{{s2}}"]');
    if(!carrierStep)throw new Error('Carrier selection unavailable');
    carrierStep.querySelectorAll('span').forEach(el=>{
      if(el.textContent.trim()==='{{c.p}}')el.remove();
    });
    script.textContent=quotePatch(script.textContent,data);
    if(name==='quote-desktop'){root.style.width='1000px';root.style.height='700px';const modal=root.querySelector('.pt-pop');modal.style.left='0';modal.style.top='0';}
    root.querySelectorAll('h2').forEach(el=>{const t=el.textContent.trim();if(t==='Spot reserved!')el.textContent='Estimate ready!';else if(t==='How soon do you need it?')el.textContent='Where do we pick it up?';else if(t==='How soon?')el.textContent='Pickup spot?';});
    root.querySelectorAll('p').forEach(el=>{if(el.textContent.includes('How firm is it?'))el.textContent='Pickup date: {{pickupTxt}}. Pick the spot so we send the right truck.';});
    root.querySelectorAll('p').forEach(el=>{if(el.textContent.includes('Check your text'))el.textContent='{{price}} estimated · $0 charged. No reservation has been made.';});
    for(const el of root.querySelectorAll('span'))if(el.textContent.trim()==='Locked 7 days')el.textContent='Estimated price';
    for(const el of root.querySelectorAll('button'))if(el.textContent.trim()==='Replay the flow')el.textContent='Done';
  }else if(kind==='promo'){
    const show=data.mode==='quack'?'{{quack}}':'{{open}}';
    Array.from(root.children).filter(el=>el.getAttribute('value')!==show).forEach(el=>el.remove());
    script.textContent=promoPatch(script.textContent);
    if(data.mode==='open'){root.style.width='1040px';root.style.height='620px';const box=root.querySelector('.m-pop');box.style.left='0';box.style.top='0';}
    else{root.style.width='490px';root.style.height='300px';const box=root.querySelector('.m-peek');box.style.bottom='0';}
    for(const a of root.querySelectorAll('a')){a.href='#quote';a.setAttribute('data-pt-cta','');}
    for(const p of root.querySelectorAll('p'))if(p.textContent.includes('We hold your spot.'))p.innerHTML=p.innerHTML.replace('We hold your spot.','No obligation.');
  }else{
    script.textContent=trackingPatch(script.textContent);
    const [copy0,map0,phone0]=Array.from(root.children);
    Object.assign(copy0.style,{left:'60px',top:'150px',width:'380px'});
    Object.assign(map0.style,{left:'470px',top:'130px',width:'660px',height:'528px'});
    Object.assign(phone0.style,{left:'1160px',top:'150px'});
    const svg0=map0.querySelector('svg');if(svg0)svg0.setAttribute('sc-camel-view-box','-5 10 975 780');
    // City labels: the template runtime wraps text in HTML spans, which SVG cannot draw, so render them as static SVG.
    const rnM=script.textContent.match(/var PT_RN = (\[[\s\S]*?\]\]);/);
    const cityFor=svg0&&Array.from(svg0.querySelectorAll('sc-for')).find(f=>f.getAttribute('list')==='{{cities}}');
    if(rnM&&cityFor){const rn=JSON.parse(rnM[1]);const want=['Seattle','Portland','San Francisco','Los Angeles','San Diego','Las Vegas','Phoenix','El Paso','Salt Lake City','Denver','Albuquerque','Dallas','Houston','San Antonio','Oklahoma City','Minneapolis','Chicago','St. Louis','Memphis','Nashville','Atlanta','New Orleans','Jacksonville','Orlando','Miami','Charlotte','Washington','New York','Boston','Detroit','Billings','Boise'];
      const g=cityFor.parentNode;g.innerHTML=rn.filter(n=>want.includes(n[2])).map(n=>'<g><circle cx="'+n[0]+'" cy="'+n[1]+'" r="3.6" fill="#FFFFFF" stroke="#4A5A6E" stroke-width="1.6"></circle><text x="'+(n[0]+7)+'" y="'+(n[1]-6)+'" stroke="#F6F4EC" stroke-width="4" paint-order="stroke" font-size="13.5">'+n[2]+'</text></g>').join('');}
    const toasts=Array.from(map0.querySelectorAll('div')).find(d=>d.style.width==='330px');
    if(toasts){toasts.className='pt-toasts';Object.assign(toasts.style,{left:'16px',right:'16px',bottom:'16px',width:'auto',flexDirection:'row-reverse',gap:'8px'});}
    const ts=doc.createElement('style');ts.textContent='.pt-toasts>*,.pt-toasts sc-for>*{flex:1 1 0;min-width:0}.pt-toasts sc-for{display:contents}.pt-toasts *{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}';doc.head.append(ts);
    for(const span of root.querySelectorAll('span'))if(span.textContent.trim()==='LIVE TRACKING')span.textContent='TRACKING DEMO';
    const desc=root.querySelector('p');if(desc)desc.textContent='See how GPS updates, delivery milestones and text alerts could appear on your phone. This is a simulated route.';
    if(data.mobile){
      const [copy,map,phone]=Array.from(root.children);
      root.style.width='390px';root.style.height='1330px';
      Object.assign(copy.style,{left:'20px',top:'30px',width:'350px',gap:'14px'});
      const title=copy.querySelector('h2');if(title)title.style.fontSize='39px';
      Object.assign(map.style,{left:'15px',top:'420px',transform:'scale(.545)',transformOrigin:'top left'});const tm=doc.createElement('style');tm.textContent='.pt-toasts sc-for>*:not(:last-child),.pt-toasts>*:not(sc-for):not(:last-child){display:none!important}';doc.head.append(tm);
      Object.assign(phone.style,{left:'60px',top:'745px'});
    }
  }
  const boot=doc.createElement('script');boot.textContent='window.__resources='+safeJSON(pack.resources)+';window.__ptData='+safeJSON(data)+';window.__ptOrigin='+safeJSON(ORIGIN)+';';
  doc.head.prepend(boot);
  if(kind==='promo'){
    const cta=doc.createElement('script');cta.textContent="document.addEventListener('click',function(e){if(e.target.closest('[data-pt-cta]')){e.preventDefault();parent.postMessage({patmosHandoff:'promo-quote'},window.__ptOrigin);}});";doc.body.append(cta);
  }
  const esc=doc.createElement('script');esc.textContent="document.addEventListener('keydown',function(e){if(e.key==='Escape')parent.postMessage({patmosHandoff:'"+(kind==='quote'?'quote-close':'promo-close')+"'},window.__ptOrigin);});";doc.body.append(esc);
  return '<!DOCTYPE html>'+doc.documentElement.outerHTML;
}
let overlay=null, tracking=null, route={from:'FL',to:'CA',miles:2730}, quoteSaved=null,quoteKey='',loading=false,trackingGeneration=0;
try{const k=JSON.parse(sessionStorage.getItem('pt_quote_resume')||'null');if(k){quoteSaved=k.saved;quoteKey=k.key;}}catch(e){}
const keepResume=()=>{try{sessionStorage.setItem('pt_quote_resume',JSON.stringify({saved:quoteSaved,key:quoteKey}))}catch(e){}};
function iframe(title){const el=document.createElement('iframe');el.title=title;el.setAttribute('scrolling','no');el.style.cssText='display:block;border:0;background:transparent;transform-origin:top left;';return el;}
function fit(frame,box,w,h,maxW,maxH){const s=Math.min(maxW/w,maxH/h);Object.assign(box.style,{width:w*s+'px',height:h*s+'px'});Object.assign(frame.style,{width:w+'px',height:h+'px',transform:'scale('+s+')'});return s;}
function clearOverlay(){
  if(!overlay)return;
  const o=overlay;overlay=null;clearTimeout(o.timer);o.host.remove();document.documentElement.style.overflow=o.previousOverflow||'';o.opener?.focus?.({preventScroll:true});
}
async function showOverlay(name,data,w,h,kind){
  if(overlay||loading)return false;
  loading=true;
  const opener=document.activeElement;
  const isNudge=kind==='nudge';
  let host,box,frame;
  try{
    const html=await prepare(name,data);
    if(overlay)return false;
    if(kind!=='quote'&&document.querySelector('dialog[open]'))return false;
    host=document.createElement('div');host.dataset.patmosOverlay=kind;
    host.style.cssText=isNudge?'position:fixed;right:8px;bottom:12px;z-index:2147483000;overflow:visible;':'position:fixed;inset:0;z-index:2147483000;background:rgba(5,20,44,.60);backdrop-filter:blur(4px);display:flex;align-items:center;justify-content:center;';
    box=document.createElement('div');box.style.cssText='position:relative;overflow:visible;';
    frame=iframe(kind==='quote'?'Your car shipping quote':'Patmos mascot');
    box.append(frame);host.append(box);
    const previousOverflow=document.documentElement.style.overflow;
    overlay={host,box,frame,w,h,kind,opener,previousOverflow};
    resizeOverlay();
    if(!isNudge)document.documentElement.style.overflow='hidden';
    host.addEventListener('click',e=>{if(e.target===host)clearOverlay()});
    document.body.append(host);
    frame.srcdoc=html;
    if(isNudge)overlay.timer=setTimeout(()=>{if(overlay?.frame===frame)clearOverlay()},11000);
    return true;
  }catch(e){console.error(e);if(overlay?.host===host)clearOverlay();return false}
  finally{loading=false}
}
function resizeOverlay(){if(!overlay)return;const {frame,box,w,h,kind}=overlay;const vw=window.innerWidth,vh=window.innerHeight;const mobile=kind==='quote'&&w===390;const maxW=mobile?vw:Math.min(vw-24,w),maxH=mobile?vh:vh-24;fit(frame,box,w,h,maxW,maxH);}
const formatDate=v=>{if(!v)return '';const d=new Date(v+'T12:00:00');return isNaN(d)?v:d.toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric'})};
function cityState(v){const s=(v||'').toUpperCase().trim();const m=s.match(/(?:^|[, ]+)([A-Z]{2})(?:\s+\d{5}(?:-\d{4})?)?$/);if(m&&stateNames[m[1]])return m[1];return Object.keys(stateNames).find(k=>stateNames[k].toUpperCase()===s);}
async function visitorRoute(){
  const form=document.getElementById('patmos-quote');
  const from=form?.elements.origin?.value||'',to=form?.elements.destination?.value||'';
  const a=cityState(from)||(await window.patmosResolvePlace?.(from))?.state;
  const b=cityState(to)||(await window.patmosResolvePlace?.(to))?.state;
  return a&&b&&a!==b?{from:a,to:b,routeLine:(stateNames[a]||a)+' → '+(stateNames[b]||b)+'? Easy.'}:{from:route.from,to:route.to,routeLine:(stateNames[route.from]||route.from)+' → '+(stateNames[route.to]||route.to)+'? Easy.'};
}
window.patmosStartFlow=async function(d){
  if(overlay?.kind==='nudge')clearOverlay();
  if(overlay||loading)return;
  if(!d.pickup&&window.__ptPending&&window.__ptPending.date){d={...d,pickup:window.__ptPending.date};}
  window.__ptPending=null;
  try{localStorage.setItem('pt_last_quote',JSON.stringify({from:d.from,to:d.to,veh:d.vehicle,date:d.pickup||'',carrier:d.carrier||'open',trip:d.roundTrip?'round':'one'}))}catch(e){}
  const key=[d.from,d.to,d.vehicle,d.pickup,d.returnDate,d.roundTrip,d.carrier].join('|');
  if(key!==quoteKey){quoteSaved=null;quoteKey=key;}
  if(d.origin===d.destination){const result=document.querySelector('#patmos-quote .patmos-result');if(result){result.textContent='For an in-state shipment, please request custom pricing.';result.dataset.message=result.textContent;}window.patmosOpenQuote?.(document.querySelector('#patmos-quote button[type=submit]'),true);return;}
  window.patmosSetTrack({from:d.origin,to:d.destination,miles:d.miles});
  const name=innerWidth<=760?'quote-phone':'quote-desktop';
  const existing=document.getElementById('patmos-quote-dialog');
  if(existing?.open)existing.close();
  const data={...d,pickupLabel:formatDate(d.pickup),returnLabel:formatDate(d.returnDate),saved:quoteSaved};
  const ok=await showOverlay(name,data,name==='quote-phone'?390:1000,name==='quote-phone'?844:700,'quote');
  if(!ok){window.patmosOpenQuote?.(document.querySelector('#patmos-quote button[type=submit]'),true);const result=document.querySelector('#patmos-quote .patmos-result');if(result){result.textContent='The quote form is temporarily unavailable. Please try again.';result.dataset.message=result.textContent;}}
};
function trackBox(){return document.querySelector('#patmos-handoff-tracking');}
function resizeTracking(){if(!tracking)return;const width=tracking.box.parentElement.clientWidth;const s=width/tracking.w;Object.assign(tracking.box.style,{width:width+'px',height:tracking.h*s+'px'});Object.assign(tracking.frame.style,{width:tracking.w+'px',height:tracking.h+'px',transform:'scale('+s+')'});}
async function mountTracking(){
  const parent=trackBox();if(!parent)return;
  const mobile=innerWidth<=760, generation=++trackingGeneration;
  try{
    const html=await prepare('tracking',{...route,mobile});if(generation!==trackingGeneration)return;if(!parent.isConnected){if(trackBox())mountTracking();return;}
    const frame=iframe('Animated car shipping tracking demo'),box=document.createElement('div');box.style.cssText='position:relative;overflow:hidden;margin:auto;';box.append(frame);parent.replaceChildren(box);
    tracking={frame,box,w:mobile?390:1440,h:mobile?1330:900,mobile};
    frame.addEventListener('load',()=>{if(tracking?.frame===frame)frame.contentWindow.postMessage({patmosHandoff:'track-route',route},ORIGIN)});
    resizeTracking();frame.srcdoc=html;
  }catch(e){console.error(e);parent.textContent='Tracking demo temporarily unavailable.';}
}
window.patmosSetTrack=function(r){if(!r||!stateNames[r.from]||!stateNames[r.to]||r.from===r.to)return;const changed=r.from!==route.from||r.to!==route.to||r.miles!==route.miles;route=r;if(changed&&tracking)tracking.frame.contentWindow?.postMessage({patmosHandoff:'track-route',route},ORIGIN)};
window.addEventListener('resize',()=>{resizeOverlay();if(tracking&&tracking.mobile!==(innerWidth<=760))mountTracking();else resizeTracking()});
window.addEventListener('message',e=>{
  if(e.origin!==ORIGIN||!overlay||e.source!==overlay.frame.contentWindow)return;
  const m=e.data;if(!m||typeof m!=='object')return;
  if(m.patmosHandoff==='quote-close'){quoteSaved=m.finished?null:(m.saved||quoteSaved);keepResume();clearOverlay();}
  else if(m.patmosHandoff==='promo-close')clearOverlay();
  else if(m.patmosHandoff==='promo-quote'){clearOverlay();window.patmosOpenQuote?.(document.querySelector('#patmos-quote button[type=submit]'));}
});
window.addEventListener('keydown',e=>{if(e.key==='Escape'&&overlay)clearOverlay()});
const busy=()=>loading||!!overlay||!!document.querySelector('dialog[open]')||!!document.activeElement?.closest('#patmos-quote');
let nudged=false;
async function nudge(){
  if(nudged||innerWidth<1000||busy()||!document.getElementById('patmos-quote'))return;
  if(scrollY<700){setTimeout(nudge,15000);return;}
  try{if(sessionStorage.getItem('patmos-nudge'))return;}catch(e){}
  const data=await visitorRoute();if(busy())return;
  if(await showOverlay('duck-popup',{...data,mode:'quack'},490,300,'nudge')){nudged=true;try{sessionStorage.setItem('patmos-nudge','1')}catch(e){}
    const x=document.createElement('button');x.type='button';x.setAttribute('aria-label','Close');x.textContent='×';
    x.style.cssText='position:absolute;left:266px;top:-12px;width:34px;height:34px;border-radius:50%;border:3px solid #fff;background:#0A2342;color:#fff;font:800 18px/1 Plus Jakarta Sans,Arial,sans-serif;cursor:pointer;box-shadow:0 6px 16px rgba(8,30,62,.3);z-index:2';
    x.addEventListener('click',clearOverlay);overlay?.box?.append(x);}
}
function boot(){
  // The page runtime can re-render and replace the tracking container after boot,
  // so keep watching and remount whenever the demo is missing from the live container.
  let pending=false;
  const ensureTracking=()=>{const box=trackBox();if(!box||pending)return;if(tracking&&tracking.box.isConnected&&box.contains(tracking.box))return;pending=true;tracking=null;setTimeout(()=>{pending=false;mountTracking();},50);};
  new MutationObserver(ensureTracking).observe(document.body,{childList:true,subtree:true});
  ensureTracking();
  setTimeout(()=>{load(innerWidth<=760?'quote-phone':'quote-desktop').catch(()=>{});},1500);
  if(innerWidth>=1000){setTimeout(()=>{load('duck-popup').catch(()=>{});},30000);setTimeout(nudge,45000);}
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot,{once:true});else boot();
})();