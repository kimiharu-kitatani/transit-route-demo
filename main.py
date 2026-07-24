from datetime import datetime

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse

app = FastAPI(title="Transit Route Demo API", description="架空データで動作する交通経路検索デモです。", version="1.0.0")
STATIONS = ["東京", "品川", "新宿", "渋谷", "横浜"]

HTML = r'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Transit Route Demo</title><style>
:root{font-family:system-ui,sans-serif;color:#162238;background:#eef4fb}*{box-sizing:border-box}body{margin:0}.container{width:min(860px,calc(100%% - 32px));margin:56px auto}.eyebrow{color:#1662c4;font-weight:700;letter-spacing:.08em;font-size:.8rem}h1{font-size:clamp(2rem,5vw,3rem);margin:0}.lead{color:#506174}.search-card,.route-card{background:#fff;border-radius:16px;box-shadow:0 8px 28px #193b6320}.search-card{display:grid;grid-template-columns:repeat(3,1fr) auto;gap:12px;padding:20px;margin:28px 0}label{display:grid;gap:6px;font-size:.88rem;font-weight:650}select,input,button{border-radius:8px;border:1px solid #c7d3e0;padding:11px;font:inherit}button{background:#1469cf;color:#fff;border:0;font-weight:700;cursor:pointer;align-self:end}.message{min-height:1.5em;font-weight:700}.notice{color:#68798d;font-size:.9rem}.route-card{padding:20px;margin:14px 0}.route-top,.times{display:flex;justify-content:space-between;align-items:center;gap:12px}.status{color:#08784c;background:#e3f8ec;padding:4px 8px;border-radius:999px;font-size:.82rem}.times{justify-content:flex-start;font-size:1.5rem;margin-top:14px}.steps{color:#516277;font-size:.9rem}footer{color:#68798d;font-size:.82rem;margin:28px 0}@media(max-width:680px){.search-card{grid-template-columns:1fr}button{align-self:stretch}}
</style></head><body><main class="container"><p class="eyebrow">PORTFOLIO DEMO</p><h1>経路検索</h1><p class="lead">Python / FastAPI で構築した、架空データによる交通経路検索デモです。</p><form id="route-form" class="search-card"><label>出発駅<select id="origin">%s</select></label><label>到着駅<select id="destination">%s</select></label><label>出発時刻<input id="departure-time" type="time" value="10:00"></label><button>経路を検索</button></form><p id="message" class="message"></p><section id="results"></section><footer>サンプルデータのみを利用しています。実在の交通事業者・路線・時刻表とは関係ありません。</footer></main><script>
const f=document.querySelector('#route-form'),r=document.querySelector('#results'),m=document.querySelector('#message'),originSelect=document.querySelector('#origin'),destinationSelect=document.querySelector('#destination');function card(x){return `<article class="route-card"><div class="route-top"><strong>${x.label}</strong><span class="status">${x.status}</span></div><div class="times"><strong>${x.departure}</strong><span>→</span><strong>${x.arrival}</strong></div><p>${x.duration} ・ ${x.fare.toLocaleString()}円 ・ 乗換 ${x.transfers}回</p><div class="steps">${x.steps.join(' → ')}</div></article>`}f.addEventListener('submit',async e=>{e.preventDefault();m.textContent='検索しています…';r.innerHTML='';const q=new URLSearchParams({origin:originSelect.value,destination:destinationSelect.value,departure_time:document.querySelector('#departure-time').value});try{const a=await fetch('/api/routes?'+q),d=await a.json();if(!a.ok)throw Error(d.detail);m.textContent=`${d.origin}から${d.destination}までの検索結果`;r.innerHTML=`<p class="notice">${d.notice}</p>`+d.routes.map(card).join('')}catch(e){m.textContent=e.message}});f.requestSubmit();
</script></body></html>''' % (''.join(f'<option>{s}</option>' for s in STATIONS), ''.join(f'<option {"selected" if s=="横浜" else ""}>{s}</option>' for s in STATIONS))

@app.get('/', response_class=HTMLResponse, include_in_schema=False)
async def home(): return HTML

@app.get('/api/routes')
async def routes(origin: str, destination: str, departure_time: str):
    if origin not in STATIONS or destination not in STATIONS: raise HTTPException(400, '駅名を選択してください。')
    if origin == destination: raise HTTPException(400, '出発駅と到着駅を別にしてください。')
    try: datetime.strptime(departure_time, '%H:%M')
    except ValueError as exc: raise HTTPException(400, '時刻は HH:MM 形式で入力してください。') from exc
    return {'origin':origin,'destination':destination,'notice':'本デモは架空の路線・時刻表データを使用しています。','routes':[
        {'label':'おすすめ','departure':departure_time,'arrival':'10:42','duration':'42分','fare':580,'transfers':1,'status':'平常運転','steps':[origin,'品川駅（乗換）',destination]},
        {'label':'乗換少なめ','departure':'10:08','arrival':'10:58','duration':'50分','fare':510,'transfers':0,'status':'3分程度の遅れ','steps':[origin,destination]}]}
