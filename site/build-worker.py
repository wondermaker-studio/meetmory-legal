"""public/ 파일을 Worker 코드 하나(dist/worker.js)에 담습니다.
Claude 클라우드 세션처럼 asset 업로드가 막힌 곳에서 배포할 때 씁니다.
  python3 build-worker.py && cd dist && npx wrangler deploy
"""
import base64, json, mimetypes, os
here = os.path.dirname(os.path.abspath(__file__))
pub, dist = os.path.join(here, "public"), os.path.join(here, "dist")
os.makedirs(dist, exist_ok=True)
files = {}
for fn in sorted(os.listdir(pub)):
    ct = mimetypes.guess_type(fn)[0] or "application/octet-stream"
    if ct.startswith("text/"): ct += "; charset=utf-8"
    files["/" + fn] = [ct, base64.b64encode(open(os.path.join(pub, fn), "rb").read()).decode()]
js = "const F=" + json.dumps(files) + """;
const bin=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
export default{async fetch(req){
  let p=new URL(req.url).pathname;if(p==='/')p='/index.html';
  const f=F[p];if(!f)return new Response('Not found',{status:404});
  return new Response(bin(f[1]),{headers:{'content-type':f[0],'cache-control':p==='/index.html'?'public, max-age=300':'public, max-age=86400'}});
}};
"""
open(os.path.join(dist, "worker.js"), "w").write(js)
open(os.path.join(dist, "wrangler.jsonc"), "w").write(json.dumps({"name": "meetmory-site", "main": "worker.js", "compatibility_date": "2026-12-01", "routes": [{"pattern": "meetmory.wondermaker.studio", "custom_domain": True}]}, indent=2))
print("dist/worker.js ready")
