"""Scheduled, privacy-safe sync through normal public browser access. No bypass."""
import argparse,datetime as dt,hashlib,json,math,subprocess,time,urllib.robotparser
from playwright.sync_api import sync_playwright

def signature(rows):return hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--full',action='store_true');args=parser.parse_args()
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True);page=browser.new_page()
        try:
            with page.expect_response(lambda r:r.request.method=='GET' and 'lost_found_items/' in r.url,timeout=60000) as event:
                page.goto('https://delhimetrorail.com/lost-found-list',wait_until='domcontentloaded',timeout=60000)
            response=event.value
            if response.status!=200:raise RuntimeError('Public source access unavailable; no bypass attempted')
            first=response.json();base=response.url.split('?')[0];expected=first['count'];size=len(first['results'])
            robot=page.request.get('https://delhimetrorail.com/robots.txt',timeout=20000)
            if robot.status!=200:raise RuntimeError('Unable to confirm source crawl policy')
            rules=urllib.robotparser.RobotFileParser();rules.parse(robot.text().splitlines())
            if not rules.can_fetch('MetroReunite','https://delhimetrorail.com/lost-found-list'):raise RuntimeError('Crawling disallowed')
            delay=max(1,rules.crawl_delay('*') or 0);total=math.ceil(expected/size);limit=total if args.full else min(10,total);rows=list(first['results'])
            def get(n):
                for attempt in range(5):
                    r=page.evaluate("""async url=>{const r=await fetch(url,{headers:{'Content-Type':'application/json'}});return {status:r.status,text:await r.text(),retry:r.headers.get('Retry-After')}}""",base+'?page='+str(n))
                    if r['status'] in (401,403):raise RuntimeError('Source restricted access; stopped without bypass')
                    if r['status']==200:return json.loads(r['text'])
                    if r['status']!=429 and r['status']<500:raise RuntimeError('Source rejected request')
                    pause=2**attempt
                    if r.get('retry'):
                        try:pause=max(pause,float(r['retry']))
                        except ValueError:
                            from email.utils import parsedate_to_datetime
                            pause=max(pause,parsedate_to_datetime(r['retry']).timestamp()-time.time())
                    if pause>300:raise RuntimeError('Source requested a long retry delay; next scheduled run will retry')
                    time.sleep(pause)
                raise RuntimeError('Transient source failures exhausted retries')
            next_request=time.monotonic()+delay
            for n in range(2,limit+1):
                time.sleep(max(0,next_request-time.monotonic()));next_request=time.monotonic()+delay
                data=get(n)
                if args.full and data['count']!=expected:raise RuntimeError('Source changed during full sync; retained previous verified archive')
                if not data.get('results'):raise RuntimeError('Unexpected empty page')
                rows.extend(data['results'])
                if n%100==0:print('Pages checked:',n,'/',limit,flush=True)
            if args.full:
                time.sleep(delay);end=get(1)
                if end['count']!=expected or signature(end['results'])!=signature(first['results']):raise RuntimeError('Snapshot consistency check failed; archive retained')
                if len(rows)!=expected or len({r['id'] for r in rows})!=expected:raise RuntimeError('Record coverage check failed; archive retained')
            payload={'rows':rows,'sourceCount':expected,'checkedAt':dt.datetime.now(dt.timezone.utc).isoformat(),'full':args.full}
            # Raw descriptions stay in memory. Only allowlisted categories are written to disk.
            subprocess.run(['node','scripts/update-snapshot.mjs'],input=json.dumps(payload,ensure_ascii=False),text=True,check=True)
        finally:browser.close()
if __name__=='__main__':main()
