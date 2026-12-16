from flask import Flask, request, redirect, jsonify, json
import time
import jiosaavn
import os
from traceback import print_exc
from flask_cors import CORS

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET", 'thankyoutonystark#weloveyou3000')
CORS(app)


@app.route('/')
def home():
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>XNS Music API</title><style>\n*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at 85% 0%,#30205e 0,transparent 45%),#090916;color:#f1efff;font:15px system-ui,sans-serif;min-height:100vh}main,nav,footer{max-width:1000px;margin:auto;padding:24px}nav{display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #ffffff15}.brand{font-weight:850;letter-spacing:3px}.logo{display:inline-grid;place-items:center;background:#b9a5ff;color:#171033;width:36px;height:36px;border-radius:12px;margin-right:10px;box-shadow:0 0 24px #8165ff50}.pill{font-size:11px;border:1px solid #a68cff40;border-radius:30px;padding:8px 12px;color:#b5c5ff}.hero{padding:42px 0 28px}.eyebrow{color:#a8a0ff;letter-spacing:3px;font-size:11px;font-weight:700}h1{font-size:clamp(44px,8vw,80px);line-height:1;letter-spacing:-.065em;margin:18px 0}h1 span{color:#b9a5ff}p{color:#aaa9c5;line-height:1.65}.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}.glass{background:linear-gradient(145deg,#ffffff0d,#ffffff03);border:1px solid #ffffff19;border-radius:24px;padding:22px;box-shadow:inset 0 1px 0 #ffffff12,0 15px 50px #0003;backdrop-filter:blur(14px)}h2{font-size:19px;margin:0 0 18px}label{display:block;color:#b5b4d0;font-size:12px;margin:12px 0 7px}input,select,button{font:inherit;border-radius:12px;padding:13px;border:1px solid #ffffff20}input,select{width:100%;background:#151329;color:#fff}button{cursor:pointer;background:#b9a5ff;color:#171033;font-weight:750;transition:transform .18s}button:active{transform:scale(.96)}button:disabled{opacity:.5}.run{width:100%;margin-top:14px}.bar{display:flex;align-items:center;justify-content:space-between;gap:10px}.small{background:#ffffff0a;color:#d1c9ff;font-size:12px;padding:8px 12px}pre{white-space:pre-wrap;overflow-wrap:anywhere;max-height:380px;overflow:auto;background:#090817;border-radius:14px;padding:16px;color:#b7c9ff;font:12px/1.65 monospace;min-height:150px}.endpoint{display:flex;align-items:center;gap:12px;padding:13px 0;border-bottom:1px solid #ffffff10;flex-wrap:wrap}.method{color:#aabfff;font:700 11px monospace;background:#28234b;padding:5px 8px;border-radius:6px}.endpoint code{flex:1;overflow-wrap:anywhere}.docs{margin-top:16px}footer{font-size:12px;color:#9290ad}a{color:#b5c5ff}@media(max-width:650px){.grid{grid-template-columns:1fr}main,nav,footer{padding:18px}.glass{padding:17px}.hero{padding-top:32px}}@media(prefers-reduced-motion:no-preference){.hero,.glass{animation:enter .5s ease both}@keyframes enter{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}}\n.tracks{margin-top:16px}.track{padding:16px 0;border-bottom:1px solid #ffffff19}.trackhead{display:flex;gap:12px;align-items:center;margin-bottom:12px}.track img{width:60px;height:60px;border-radius:12px;object-fit:cover}.track audio{width:100%;height:42px}.track p{margin:4px 0;font-size:12px}.track a{font-size:12px;display:inline-block;margin-top:8px}.trackcontrols{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.play{border-radius:50%;width:48px;height:48px;padding:0}.trackcontrols input{flex:1;min-width:80px;padding:0;accent-color:#b9a5ff}.track .message{color:#b9a5ff;min-height:20px}.grid{grid-template-columns:1fr}summary{cursor:pointer;color:#b9a5ff}details button{margin-top:15px}.run,.play,.logo{background:linear-gradient(120deg,#b9a5ff,#79baff)}.track img{box-shadow:0 0 24px #866bff55}body{background:radial-gradient(ellipse at 85% 0%,#30205e,transparent 48%),radial-gradient(ellipse at 0% 55%,#10294b,transparent 45%),#090916}</style></head><body><nav><div class="brand"><span class="logo">X</span>XNS / API</div><span class="pill">● Dashboard v5.0</span></nav><main><section class="hero"><div class="eyebrow">DEVELOPER PLATFORM / MUSIC</div><h1>Music.<br><span>Developer API.</span></h1><p>Explore music metadata, albums and playlists through a simple JSON API.</p></section><div class="grid"><section class="glass"><h2>API Playground</h2><form id="test"><label for="endpoint">Endpoint</label><select id="endpoint"><option value="/song/">Song search</option><option value="/song/get/">Song details</option><option value="/album/">Album</option><option value="/playlist/">Playlist</option><option value="/lyrics/">Lyrics</option><option value="/result/">Search / URL</option></select><label for="query" id="ql">Song name</label><input id="query" required placeholder="Arijit Singh"><button class="run" id="run">Send request ↗</button></form><p id="url" style="font:12px monospace;overflow-wrap:anywhere"></p></section></div><section class="glass tracks" id="tracks" hidden><h2>Music player</h2><p>Play available previews or audio from XNS YouTube API where authorized.</p><div id="songs"></div></section><details class="glass docs" id="response"><summary>JSON response · <span id="status">Ready</span></summary><button class="small" id="copy">Copy JSON</button><pre id="output">// Your API response will appear here.</pre></details><section class="glass docs"><h2>Endpoint reference</h2><div id="docs"></div></section></main><footer>Interface by XNS · Based on <a href="https://github.com/cyberboysumanjay/JioSaavnAPI">JioSaavnAPI by Sumanjay</a> (MIT) · Unofficial API</footer><script>\nconst $=id=>document.getElementById(id), paths=[[\'/song/\',\'query\',\'Search by song name\'],[\'/song/get/\',\'id\',\'Song ID\'],[\'/album/\',\'query\',\'Album URL\'],[\'/playlist/\',\'query\',\'Playlist URL\'],[\'/lyrics/\',\'query\',\'Song ID or URL\'],[\'/result/\',\'query\',\'Song name or URL\']];function update(){let p=paths.find(x=>x[0]===$(\'endpoint\').value);$(\'ql\').textContent=p[2];$(\'query\').placeholder=p[2];$(\'url\').textContent=p[0]+\'?\'+p[1]+\'=\'+encodeURIComponent($(\'query\').value)}$(\'endpoint\').onchange=update;$(\'query\').oninput=update;update();async function copy(t,b){try{await navigator.clipboard.writeText(t);b.textContent=\'Copied\';setTimeout(()=>b.textContent=b.dataset.label||\'Copy\',1200)}catch{b.textContent=\'Copy unavailable\'}}$(\'copy\').dataset.label=\'Copy JSON\';$(\'copy\').onclick=()=>copy($(\'output\').textContent,$(\'copy\'));for(const p of paths){let row=document.createElement(\'div\');row.className=\'endpoint\';let method=document.createElement(\'span\');method.className=\'method\';method.textContent=\'GET\';let code=document.createElement(\'code\');code.textContent=p[0]+\'?\'+p[1]+\'=…\';let b=document.createElement(\'button\');b.className=\'small\';b.textContent=\'Copy\';b.onclick=()=>copy(location.origin+p[0]+\'?\'+p[1]+\'=\',b);row.append(method,code,b);$(\'docs\').append(row)}function safeUrl(v){try{const u=new URL(v);return u.protocol===\'https:\'?u.href:null}catch{return null}}let cooldown=0;function renderSongs(data){const root=$(\'songs\');root.replaceChildren();const items=Array.isArray(data)?data:Array.isArray(data?.songs)?data.songs:[data];for(const song of items){if(!song||typeof song!==\'object\'||!(song.song||song.title))continue;let url=safeUrl(song.media_preview_url);const restricted=String(song.disabled).toLowerCase()===\'true\'||/pro only/i.test(song.disabled_text||\'\');const card=document.createElement(\'article\');card.className=\'track\';const head=document.createElement(\'div\');head.className=\'trackhead\';const img=safeUrl(song.image);if(img){const cover=document.createElement(\'img\');cover.src=img;cover.alt=\'Album cover\';head.append(cover)}const info=document.createElement(\'div\');const name=document.createElement(\'strong\');name.textContent=song.song||song.title;const artist=document.createElement(\'p\');artist.textContent=song.singers||song.primary_artists||\'\';info.append(name,artist);head.append(info);card.append(head);const msg=document.createElement(\'p\');msg.className=\'message\';const link=document.createElement(\'a\');link.href=safeUrl(song.perma_url)||\'https://www.jiosaavn.com/search/\'+encodeURIComponent(song.song||song.title);link.target=\'_blank\';link.rel=\'noopener noreferrer\';link.textContent=\'Listen on JioSaavn ↗\';{let usingFallback=false;const player=document.createElement(\'audio\');player.preload=\'none\';const controls=document.createElement(\'div\');controls.className=\'trackcontrols\';const play=document.createElement(\'button\');play.className=\'play\';play.textContent=\'▶\';play.setAttribute(\'aria-label\',\'Play preview\');const seek=document.createElement(\'input\');seek.type=\'range\';seek.min=0;seek.max=100;seek.value=0;seek.disabled=true;seek.setAttribute(\'aria-label\',\'Seek\');const time=document.createElement(\'span\');time.textContent=\'0:00\';const volume=document.createElement(\'input\');volume.type=\'range\';volume.min=0;volume.max=1;volume.step=.05;volume.value=1;volume.setAttribute(\'aria-label\',\'Volume\');volume.style.maxWidth=\'85px\';volume.oninput=()=>player.volume=Number(volume.value);const fmt=n=>Math.floor(n/60)+\':\'+String(Math.floor(n%60)).padStart(2,\'0\');function fail(){cooldown=Date.now()+60000;msg.textContent=\'Preview failed. Retry after 60 seconds or open the official link.\'; if(!restricted && !usingFallback){url=null;}play.textContent=\'▶\';}player.onerror=fail;player.onplay=()=>{root.querySelectorAll(\'audio\').forEach(a=>{if(a!==player)a.pause()});play.textContent=\'Ⅱ\';msg.textContent=usingFallback?\'Playing XNS audio\':\'Playing JioSaavn preview\';};player.onpause=player.onended=()=>play.textContent=\'▶\';player.ontimeupdate=()=>{if(Number.isFinite(player.duration)&&player.duration>0){seek.disabled=false;seek.value=100*player.currentTime/player.duration;time.textContent=fmt(player.currentTime)+\' / \'+fmt(player.duration)}};seek.oninput=()=>{if(Number.isFinite(player.duration))player.currentTime=player.duration*Number(seek.value)/100};play.onclick=async()=>{if(!player.paused){player.pause();return}if(Date.now()<cooldown){msg.textContent=\'Please wait \'+Math.ceil((cooldown-Date.now())/1000)+\' seconds before retrying.\';return}if((restricted&&!usingFallback)||!url){play.disabled=true;msg.textContent=\'Finding XNS audio…\';try{const q=new URLSearchParams({title:song.song||song.title,artist:song.singers||song.primary_artists||\'\'});const r=await fetch(\'/preview-fallback?\'+q);const d=await r.json();if(!r.ok||!d.url){msg.textContent=d.error||\'No matching preview available\';return}url=d.url.startsWith(\'/xns-stream?\')?d.url:safeUrl(d.url);usingFallback=true;player.removeAttribute(\'src\');}catch{msg.textContent=\'Fallback unavailable\';return}finally{play.disabled=false}}if(!url)return;if(!player.getAttribute(\'src\')||player.error){player.src=url;}msg.textContent=\'Loading preview…\';try{await player.play()}catch(e){if(e.name!==\'AbortError\')fail()}};controls.append(play,seek,time,volume);card.append(player,controls);msg.textContent=restricted||!url?\'Play to search XNS for available audio\':\'Preview · loads only when played\';}card.append(msg,link);root.append(card)}$(\'tracks\').hidden=!root.childElementCount}$(\'test\').onsubmit=async e=>{e.preventDefault();$(\'songs\').querySelectorAll(\'audio\').forEach(a=>{a.pause();a.removeAttribute(\'src\');a.load()});$(\'tracks\').hidden=true;$(\'songs\').replaceChildren();if(location.protocol===\'file:\'){$(\'status\').textContent=\'Preview only\';$(\'output\').textContent=\'Deploy app.py to test the real API.\';return}let t=performance.now();$(\'run\').disabled=true;$(\'status\').textContent=\'Requesting…\';try{let r=await fetch($(\'url\').textContent);let raw=await r.text();try{const data=JSON.parse(raw);$(\'output\').textContent=JSON.stringify(data,null,2);if(r.ok)renderSongs(data)}catch{$(\'output\').textContent=raw}$(\'status\').textContent=\'HTTP \'+r.status+\' · \'+Math.round(performance.now()-t)+\' ms\'}catch(e){$(\'status\').textContent=\'Request failed\';$(\'output\').textContent=e.message}finally{$(\'run\').disabled=false}};\n</script></body></html>\n'



@app.route('/preview-fallback')
def preview_fallback():
    from urllib.parse import urlencode
    title = request.args.get('title','').strip()[:200]
    artist = request.args.get('artist','').strip()[:200]
    if not title: return jsonify(error='Song title required'), 400
    if not os.environ.get('XNS_YOUTUBE_API_KEY'): return jsonify(error='Set XNS_YOUTUBE_API_KEY in Vercel settings'), 503
    return jsonify(url='/xns-stream?'+urlencode({'query': title+' '+artist}), source='XNS')

@app.route('/xns-stream')
def xns_stream():
    import requests, re
    from flask import Response, stream_with_context
    key = os.environ.get('XNS_YOUTUBE_API_KEY')
    query = request.args.get('query','').strip()[:400]
    if not key or not query: return jsonify(error='Missing API configuration or query'), 400
    base = 'https://xnsapi.up.railway.app'
    headers = {'X-API-Key': key}
    if request.headers.get('Range'): headers['Range'] = request.headers['Range']
    try:
        r = requests.get(base+'/audio', params={'query':query}, headers=headers, stream=True, timeout=(8,25), allow_redirects=False)
        if r.ok and 'json' in r.headers.get('Content-Type','').lower():
            data = r.json(); r.close()
            obj = data.get('data',data) if isinstance(data,dict) else {}
            if not isinstance(obj,dict): obj = {}
            vid = obj.get('video_id') or obj.get('videoId') or obj.get('id')
            if not isinstance(vid,str) or not re.fullmatch(r'[A-Za-z0-9_-]{11}',vid):
                return jsonify(error='Upstream JSON has no supported video ID'), 502
            r = requests.get(base+'/stream',params={'id':vid},headers=headers,stream=True,timeout=(8,25),allow_redirects=False)
        ct = r.headers.get('Content-Type','').split(';')[0].lower()
        if r.status_code not in (200,206) or not ct.startswith('audio/'):
            status=r.status_code; r.close()
            return jsonify(error='Audio unavailable from XNS', upstream_status=status), 429 if status==429 else 502
        out = {k:r.headers[k] for k in ('Content-Type','Content-Length','Content-Range','Accept-Ranges') if k in r.headers}
        def chunks():
            try: yield from r.iter_content(65536)
            finally: r.close()
        return Response(stream_with_context(chunks()),status=r.status_code,headers=out)
    except (requests.RequestException, ValueError):
        return jsonify(error='XNS audio service unavailable'), 502

@app.route('/song/')
def search():
    lyrics = False
    songdata = True
    query = request.args.get('query')
    lyrics_ = request.args.get('lyrics')
    songdata_ = request.args.get('songdata')
    if lyrics_ and lyrics_.lower() != 'false':
        lyrics = True
    if songdata_ and songdata_.lower() != 'true':
        songdata = False
    if query:
        return jsonify(jiosaavn.search_for_song(query, lyrics, songdata))
    else:
        error = {
            "status": False,
            "error": 'Query is required to search songs!'
        }
        return jsonify(error)


@app.route('/song/get/')
def get_song():
    lyrics = False
    id = request.args.get('id')
    lyrics_ = request.args.get('lyrics')
    if lyrics_ and lyrics_.lower() != 'false':
        lyrics = True
    if id:
        resp = jiosaavn.get_song(id, lyrics)
        if not resp:
            error = {
                "status": False,
                "error": 'Invalid Song ID received!'
            }
            return jsonify(error)
        else:
            return jsonify(resp)
    else:
        error = {
            "status": False,
            "error": 'Song ID is required to get a song!'
        }
        return jsonify(error)


@app.route('/playlist/')
def playlist():
    lyrics = False
    query = request.args.get('query')
    lyrics_ = request.args.get('lyrics')
    if lyrics_ and lyrics_.lower() != 'false':
        lyrics = True
    if query:
        id = jiosaavn.get_playlist_id(query)
        songs = jiosaavn.get_playlist(id, lyrics)
        return jsonify(songs)
    else:
        error = {
            "status": False,
            "error": 'Query is required to search playlists!'
        }
        return jsonify(error)


@app.route('/album/')
def album():
    lyrics = False
    query = request.args.get('query')
    lyrics_ = request.args.get('lyrics')
    if lyrics_ and lyrics_.lower() != 'false':
        lyrics = True
    if query:
        id = jiosaavn.get_album_id(query)
        songs = jiosaavn.get_album(id, lyrics)
        return jsonify(songs)
    else:
        error = {
            "status": False,
            "error": 'Query is required to search albums!'
        }
        return jsonify(error)


@app.route('/lyrics/')
def lyrics():
    query = request.args.get('query')

    if query:
        try:
            if 'http' in query and 'saavn' in query:
                id = jiosaavn.get_song_id(query)
                lyrics = jiosaavn.get_lyrics(id)
            else:
                lyrics = jiosaavn.get_lyrics(query)
            response = {}
            response['status'] = True
            response['lyrics'] = lyrics
            return jsonify(response)
        except Exception as e:
            error = {
                "status": False,
                "error": str(e)
            }
            return jsonify(error)

    else:
        error = {
            "status": False,
            "error": 'Query containing song link or id is required to fetch lyrics!'
        }
        return jsonify(error)


@app.route('/result/')
def result():
    lyrics = False
    query = request.args.get('query')
    lyrics_ = request.args.get('lyrics')
    if lyrics_ and lyrics_.lower() != 'false':
        lyrics = True

    if 'saavn' not in query:
        return jsonify(jiosaavn.search_for_song(query, lyrics, True))
    try:
        if '/song/' in query:
            print("Song")
            song_id = jiosaavn.get_song_id(query)
            song = jiosaavn.get_song(song_id, lyrics)
            return jsonify(song)

        elif '/album/' in query:
            print("Album")
            id = jiosaavn.get_album_id(query)
            songs = jiosaavn.get_album(id, lyrics)
            return jsonify(songs)

        elif '/playlist/' or '/featured/' in query:
            print("Playlist")
            id = jiosaavn.get_playlist_id(query)
            songs = jiosaavn.get_playlist(id, lyrics)
            return jsonify(songs)

    except Exception as e:
        print_exc()
        error = {
            "status": True,
            "error": str(e)
        }
        return jsonify(error)
    return None


if __name__ == '__main__':
    app.debug = True
    app.run(host='0.0.0.0', port=5100, use_reloader=True, threaded=True)
