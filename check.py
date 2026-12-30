#!/usr/bin/env python3
"""Read every page of the recap as a person would see it, and fail on words that look wrong.

    python3 build.py --web site && python3 check.py        add --shots DIR to keep a picture of every page,
                                                              --picture for the saved pictures alone,
                                                              --tape to make the film's sound again

  spacing   Thai has a space where it meets any other letters or digits, and round a name that isn't Thai.
            In every language a name never sticks to the word beside it, and there are no double spaces.
  words     both languages have every line, no {holes}, no "undefined", no Thai on a page in another language
  picture   in the saved picture the title, the card, the graphs and the credit keep their distance, on all ten cards
  film      the saved video says its true length at the front, where every player looks, and it is as long as it should be
  cut       nothing the AI wrote within the prompt's limits is shortened, and no words stand outside the screen

Words in Chinese, Japanese or Korean are left as they were typed: those languages need no space there.
Needs the Python package playwright and a browser (set CHROME to its path if it is not found).
"""
import functools, http.server, json, os, pathlib, re, shutil, subprocess, sys, threading

here = pathlib.Path(__file__).resolve().parent
shots = pathlib.Path(sys.argv[sys.argv.index('--shots') + 1]) if '--shots' in sys.argv else None
only = '--picture' in sys.argv
TH, NOT = 'ก-ฺเ-๛', r'[^\W_ก-๛]'
STUCK = re.compile('[%s]%s|[%%+]?%s?(?<=%s|[%%+])[%s]' % (TH, NOT, NOT, NOT, TH))
bad = []
NAMES = ('ติดบัฟ AI ขึ้นแรงค์ S+', 'แอดปลานิล')  # the maker's own names stay Thai in every language


def look(where, s, name='', data='', thai=True):
    s = s.replace('\n', ' / ').strip()
    if not s:
        return
    t = s.replace(name, '\0') if name else s
    m = STUCK.search(t) or name and (re.search('[%s]\0' % TH, t) and not re.match('[%s]' % TH, name) or re.search('\0[%s]' % TH, t) and not re.search('[%s]$' % TH, name) or re.search(r'[A-Za-z0-9]\0|\0[A-Za-z0-9]', t))
    if m:
        bad.append('%s: no space in "%s"' % (where, s))
    if re.search(r'\S  +\S|\{\w*\}|undefined|\bNaN\b|\bnull\b|\[object', s):
        bad.append('%s: odd words in "%s"' % (where, s))
    for x in NAMES:
        t = t.replace(x, '')
    if not thai and re.search('[%s]' % TH, t) and not all(w in data for w in re.findall('[ก-๛]+', t)):
        bad.append('%s: Thai on a page that is not Thai, "%s"' % (where, s))


def leaves(o, path=''):
    if isinstance(o, str):
        yield path, o
    elif isinstance(o, (dict, list)):
        for k, v in o.items() if isinstance(o, dict) else enumerate(o):
            yield from leaves(v, '%s.%s' % (path, k))


# ---- the words as they are written, in both languages
js = lambda code: json.loads(subprocess.run(['node', '-e', code], capture_output=True, text=True, check=True, cwd=here).stdout)
read = lambda f: json.loads((here / f).read_text(encoding='utf-8'))
home = js("const s=require('fs').readFileSync('site/home.js','utf8'),a=s.indexOf('const WORDS=')+12;console.log(JSON.stringify(eval('('+s.slice(a,s.indexOf('};',a)+1)+')')))")
own = read('src/web.json')
pairs = [('site/home.js', home['th'], home['en']), ('src/web.json', own['th'], own['en'])]
pairs += [('data/sample ' + k, read('data/sample.th.json')[k], read('data/sample.en.json')[k]) for k in ('words', 'types')]
for f, th, en in pairs:
    a, b = dict(leaves(th)), dict(leaves(en))
    for k in sorted(set(a) ^ set(b)):
        bad.append('%s: %s is missing in %s' % (f, k, 'English' if k in a else 'Thai'))
    for k in sorted(set(a) & set(b)):
        if not a[k].strip() or not b[k].strip():
            bad.append('%s: %s is empty' % (f, k))
        if re.search('[ก-๛]', b[k]) and k != '.lang':
            bad.append('%s: Thai in the English %s' % (f, k))
        if a[k] == b[k] and re.search('[A-Za-z]{3}', a[k]):
            bad.append('%s: %s is the same in both languages, "%s"' % (f, k, a[k]))
        look(f + ' ' + k, b[k].replace('{name}', 'Sam').replace('{n}', '9').replace('{m}', 'Mar').replace('{k}', 'May'))
for f in ('index', 'terms'):
    for s in re.findall(r'content="([^"]*)"|>([^<]+)<', re.sub(r'(?s)<style>.*?</style>|<script.*?</script>', '', (here / 'site' / (f + '.html')).read_text(encoding='utf-8'))):
        look('site/%s.html' % f, re.sub(r'\s+', ' ', s[0] or s[1]))

# ---- the words as they stand on the screen
TH_ = dict(lang='th', list=['ask ทำไมแมวชอบนอนในกล่อง @1', 'ask ใช้ChatGPTแปลป้าย @2', 'ask ตั้งชื่อแมว @3', 'code เว็บร้านกาแฟ v2 @4', 'code แก้ปุ่มสั่งกาแฟ @5', 'design โลโก้ร้านกาแฟ @6', 'learn ฝึกภาษาญี่ปุ่นN5 @8', 'write จดหมายถึงโรงเรียน @10'],
    shift=[['ask', 'ม.ค. - มี.ค.', 'ถามAIเรื่องแมว3ตัวทุกวัน'], ['code', 'เม.ย. - พ.ค.', 'ลงมือทำเว็บด้วยReact']], built=[['code', 'เว็บร้านกาแฟ', 'ทำด้วยNext.js'], ['design', 'โลโก้ร้าน', 'รูปถ้วยกับแมว'], ['learn', 'ตารางคันจิ', 'ครบ80ตัว'], ['write', 'จดหมาย', '2หน้า']],
    yes=['สีอุ่น', 'ฟอนต์ใหญ่18px'], no=['ภาษาทางการ', 'รูปรก'], habits=[['again', 'ขออีกแบบ', 'ขอโลโก้7รอบจนพอใจ'], ['lock', 'ต้องมีแมว', 'ทุกโลโก้มีแมวอยู่ด้วย']], words=['แมว', 'กาแฟ', 'โลโก้', 'เว็บ'], again='แมว', odd=[['แมวฝันไหม', 'ม.ค.'], ['AIกินข้าวหรือยัง', 'มี.ค.']], first=['ม.ค.', 'ถามเรื่องแมวกับกล่อง'], last=['ต.ค.', 'จดหมายถึงโรงเรียน'], life=[['tired', 3], ['country', 9]])
EN_ = dict(lang='en', list=['story the fox who sold clouds @1', 'story chapter two of the fox @2', 'study notes on tides @4', 'study tide data table @5', 'learn guitar chords @6', 'game a tiny fishing game @7', 'game fish names @8', 'story fox ending @10'],
    shift=[['story', 'Jan - Mar', 'wrote about a fox and its clouds'], ['game', 'Jul - Sep', 'made a small game about fishing']], built=[['story', 'The cloud fox', 'a short story'], ['game', 'Tiny fishing', 'a web game'], ['study', 'Tide table', '12 months'], ['learn', 'Chord book', '20 chords']],
    yes=['short lines', 'warm colours'], no=['long intros', 'grey pages'], habits=[['again', 'One more ending', 'asked for the end five times'], ['rest', 'Sleep on it', 'came back to the game a week later']], words=['fox', 'tide', 'game', 'fish'], again='fox', odd=[['can a cloud be owned', 'Jan'], ['do fish get bored', 'Aug']], first=['Jan', 'the fox who sold clouds'], last=['Oct', 'the fox gets an ending'], life=[['job', 3], ['country', 5], ['tired', 11]])
JA_ = dict(lang='ja', list=['ask 猫が箱を好きな理由 @1', 'ask 猫の名前を考える @2', 'code カフェの注文サイト @4', 'code カフェのメニュー @5', 'design カフェのロゴ @6', 'learn 英語の発音 @8', 'write 学校への手紙 @10', 'ask パンの作り方 @11'],
    shift=[['ask', '1月～3月', '毎日猫のことを聞いていた'], ['code', '4月～5月', 'カフェのサイトを作った']], built=[['code', '注文サイト', 'カフェのページ'], ['design', '猫のロゴ', 'カップと猫'], ['learn', '発音ノート', '毎朝の練習'], ['write', '学校への手紙', '先生あて']],
    yes=['暖かい色', '大きな文字'], no=['かたい言葉', '長い説明'], habits=[['again', 'もう一回', '気に入るまでロゴを直した'], ['lock', '猫は必ず', 'どのロゴにも猫がいる']], words=['猫', 'カフェ', 'ロゴ', 'サイト'], again='カフェ', odd=[['猫は夢を見るの', '1月'], ['パンは生きているの', '11月']], first=['1月', '猫と箱の話'], last=['11月', 'パンの作り方'])
ZH_ = dict(JA_, lang='zh', list=['ask 猫为什么喜欢箱子 @1', 'ask 给猫起名字 @2', 'code 咖啡店点单网站 @4', 'code 咖啡店菜单页 @5', 'design 咖啡店标志 @6', 'learn 日语发音 @8', 'write 给学校的信 @10', 'ask 做面包的方法 @11'], shift=[['ask', '1月-3月', '每天都在问猫的事'], ['code', '4月-5月', '做了咖啡店的网站']], built=[['code', '点单网站', '咖啡店页面'], ['design', '猫的标志', '杯子和猫'], ['learn', '发音笔记', '每天早上练习'], ['write', '给学校的信', '写给老师']], yes=['暖色', '大字'], no=['官话', '太长的说明'], habits=[['again', '再来一版', '标志改到满意为止'], ['lock', '一定有猫', '每个标志里都有猫']], words=['猫', '咖啡店', '标志', '网站'], again='咖啡店', odd=[['猫会做梦吗', '1月'], ['面包是活的吗', '11月']], first=['1月', '猫和箱子'], last=['11月', '做面包的方法'])
KO_ = dict(JA_, lang='ko', list=['ask 고양이가 상자를 좋아하는 이유 @1', 'ask 고양이 이름 짓기 @2', 'code 카페 주문 사이트 @4', 'code 카페 메뉴 화면 @5', 'design 카페 로고 @6', 'learn 일본어 발음 @8', 'write 학교에 보내는 편지 @10', 'ask 빵 굽는 법 @11'], shift=[['ask', '1월-3월', '매일 고양이 이야기를 물었다'], ['code', '4월-5월', '카페 사이트를 만들었다']], built=[['code', '주문 사이트', '카페 화면'], ['design', '고양이 로고', '컵과 고양이'], ['learn', '발음 노트', '아침 연습'], ['write', '학교 편지', '선생님께']], yes=['따뜻한 색', '큰 글자'], no=['딱딱한 말', '긴 설명'], habits=[['again', '한 번 더', '마음에 들 때까지 고쳤다'], ['lock', '고양이 필수', '로고마다 고양이가 있다']], words=['고양이', '카페', '로고', '사이트'], again='카페', odd=[['고양이도 꿈을 꾸나요', '1월'], ['빵은 살아 있나요', '11월']], first=['1월', '고양이와 상자'], last=['11월', '빵 굽는 법'])
RUNS = [('th-Nina', dict(TH_, name='Nina')), ('th-กะทิ', dict(TH_, name='กะทิ')), ('th-none', dict(TH_, name='')), ('th-long', dict(TH_, name='Kanokwan Sri')), ('th-emoji', dict(TH_, name='กะทิ🐱')), ('th-🐱', dict(TH_, name='🐱')), ('th-mixed', dict(TH_, name='กะทิ99')), ('th-美咲', dict(TH_, name='美咲', list=TH_['list'] + ['ask 猫の名前 @7', 'write ป้ายภาษาจีน欢迎 @9'], yes=['สีแบบ和風', 'ตัวใหญ่'])),
        ('en-Sam', dict(EN_, name='Sam')), ('en-none', dict(EN_, name='')), ('en-Thai-things', dict(TH_, lang='en', name='กะทิ')), ('ja', dict(JA_, name='美咲')), ('zh', dict(ZH_, name='小雨')), ('ko', dict(KO_, name='민지')), ('ko-no-lang', dict(KO_, lang='', name='민지'))]
HOOK = """(()=>{const T=window.DRAWN=new Set(),f=CanvasRenderingContext2D.prototype.fillText;CanvasRenderingContext2D.prototype.fillText=function(s,...a){T.add(String(s));if(this.canvas.width===1080)mark('text',this,()=>{const m=this.measureText(s),[x,y]=a,l=x-m.actualBoundingBoxLeft,r=x+m.actualBoundingBoxRight;return[l,y-m.actualBoundingBoxAscent,r,y+m.actualBoundingBoxDescent]},s);return f.call(this,s,...a)};
 const B=window.BOXES=[],mark=(kind,g,box,s='')=>{const m=g.getTransform(),[l,t,r,b]=box(),p=[[l,t],[r,t],[l,b],[r,b]].map(([x,y])=>[m.a*x+m.c*y+m.e,m.b*x+m.d*y+m.f]);B.push([kind,String(s),Math.min(...p.map(q=>q[0])),Math.min(...p.map(q=>q[1])),Math.max(...p.map(q=>q[0])),Math.max(...p.map(q=>q[1]))])},R=CanvasRenderingContext2D.prototype.roundRect;
 CanvasRenderingContext2D.prototype.roundRect=function(x,y,w,h,...z){if(this.canvas.width===1080&&w===76&&h===107)mark('card',this,()=>[x,y,x+w,y+h]);return R.call(this,x,y,w,h,...z)}})()"""
AIR = 60  # the least distance between two groups in the saved picture, of 1920
READ = """()=>{const on=document.querySelector('section.on')||document.body,W=innerWidth,H=innerHeight,out=[],off=[];
 const flows=e=>getComputedStyle(e).display.startsWith('inline')&&!/flex|grid/.test(getComputedStyle(e.parentElement).display);
 for(const e of on.querySelectorAll('*')){if(!e.checkVisibility({visibilityProperty:true})||/^(SCRIPT|STYLE|TEXTAREA)$/.test(e.tagName)||e!==on&&flows(e))continue;
  let s='';const walk=n=>{for(const c of n.childNodes){if(c.nodeType===3)s+=c.data;else if(c.tagName==='BR')s+='\\n';else if(c.nodeType===1&&flows(c))walk(c)}};walk(e);s=s.trim();if(!s)continue;out.push(s);
  const r=document.createRange();r.selectNodeContents(e);const b=r.getBoundingClientRect();if(b.width&&!e.closest('.scene')&&(b.left<-1||b.right>W+1||b.top<-1||b.bottom>H+1))off.push(s)}
 const d=[...window.DRAWN];window.DRAWN.clear();return{page:document.getElementById('stage')?.dataset.page||'home',out,off,drawn:d,aria:[...on.querySelectorAll('[aria-label]')].map(e=>e.ariaLabel)}}"""


class Quiet(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        self.send_response(204), self.end_headers()

    def log_message(self, *a):
        pass


def walk(g, run, data, small):
    name, flat, seen, got = data.get('name', ''), json.dumps(data, ensure_ascii=False), [], ''
    for _ in range(40):
        g.wait_for_timeout(120)
        q = g.evaluate(READ)
        where = '%s %s' % (run, q['page'])
        for s in q['out'] + q['drawn'] + q['aria']:
            look(where, s, name, flat, thai=data['lang'] == 'th')
        got += '\n'.join(q['out'] + q['drawn']) + '\n'
        bad.extend('%s: outside the screen, "%s"' % (where, s.replace('\n', ' / ')) for s in q['off'])
        if shots and (not seen or seen[-1] != q['page']) and q['page'] != 'beat':
            g.screenshot(path=str(shots / ('%s-%02d-%s.png' % (run, len(seen), q['page']))))
        seen.append(q['page'])
        if q['page'] == 'summary':
            break
        g.evaluate("document.getElementById('next').click()")
    else:
        bad.append(run + ': did not get to the end, ' + ' '.join(seen))
    # the page of what they came through is there only for those who have it
    if 'list' in data and ('life' in seen) != bool(data.get('life')):
        bad.append(run + ': the page "life" is %s' % ('there without a reason' if 'life' in seen else 'missing'))
    # what is on the page has to be there whole
    bare = lambda s: re.sub(r'\s+', '', s)
    all_ = bare(got)
    for k, page in (('shift', 'shift'), ('built', 'built'), ('yes', 'taste'), ('no', 'taste'), ('habits', 'habits'), ('odd', 'gacha'), ('first', 'ends'), ('last', 'ends')):
        if page in seen:
            for x in data.get(k, []):
                for s in [x] if isinstance(x, str) else x[0 if k in ('odd',) else 1:]:
                    if bare(s) not in all_ and not (k == 'odd'):
                        bad.append('%s %s: cut short, "%s"' % (run, page, s))
    sys.stdout.flush()
    print('%-16s %s' % (run, ' '.join(p for p in seen if p != 'beat')))


def picture(g, run):
    """Press Save, and measure the picture that comes: title and year, card, graphs, credit, from top to bottom."""
    g.evaluate('BOXES.length=0')
    with g.expect_download(timeout=60000) as d:
        g.click('#keep')
    if shots:
        d.value.save_as(str(shots / ('saved-%s.png' % run)))
    box = g.evaluate('BOXES')
    card = [b for b in box if b[0] == 'card'][-1]
    text = [b for b in box if b[0] == 'text' and b[5] > b[3]]
    head = [b for b in text if b[5] < card[3] + 60 and b[3] < 330]
    foot = [b for b in text if b[3] > 1780]
    mid = [b for b in text if b not in head and b not in foot and b[3] > card[5] - 40]
    side = [b for b in text if b not in head and b not in foot and b not in mid]
    gaps = {'title to card': card[3] - max(b[5] for b in head), 'card to graphs': min(b[3] for b in mid) - card[5],
            'graphs to credit': min(b[3] for b in foot) - max(b[5] for b in mid), 'credit to edge': 1920 - max(b[5] for b in foot)}
    for k, v in gaps.items():
        if v < AIR:
            bad.append('%s: %s is only %d' % (run, k, v))
    if min([b[2] for b in side] or [999]) < card[4] + 20:
        bad.append(run + ': the numbers touch the card')
    for b in text:
        if b[2] < 24 or b[4] > 1056:
            bad.append('%s: "%s" is too near the side' % (run, b[1]))
    print('%-22s %s' % (run, ', '.join('%s %d' % x for x in gaps.items())))


def film(g, run, hide=False):
    """Press Video, wait, press Save, and read the file itself: its length, its pieces, its sound."""
    want = float(re.search(r'const REEL=\{.*?end:([\d.]+)', (here / 'src/js/film.js').read_text(encoding='utf-8'))[1])
    g.click('#clip')
    if hide:  # another tab comes in front for five seconds
        turn = "h=>{Object.defineProperty(document,'hidden',{get:()=>h,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}"
        g.wait_for_timeout(5000), g.evaluate(turn, True), g.wait_for_timeout(5000), g.evaluate(turn, False)
    g.wait_for_selector('#view video', timeout=90000)
    with g.expect_download() as d:
        g.click('#save')
    out = (shots or here / 'out') / ('%s-%s' % (run, d.value.suggested_filename))
    out.parent.mkdir(exist_ok=True)
    d.value.save_as(str(out))
    b = out.read_bytes()
    if out.suffix != '.mp4':
        print(run + ': %s, its length is not looked at' % out.name)
        return
    at, found = 0, {}
    while at + 8 <= len(b):
        n = int.from_bytes(b[at:at + 4], 'big') or len(b) - at
        found.setdefault(b[at + 4:at + 8], b[at + 8:at + n])
        at += n
    head = found.get(b'moov', b'')
    says = []
    for m in re.finditer(b'mvhd|mdhd', head):
        p = m.end()
        says.append(int.from_bytes(head[p + 24:p + 32], 'big') / int.from_bytes(head[p + 20:p + 24], 'big') if head[p] else int.from_bytes(head[p + 16:p + 20], 'big') / int.from_bytes(head[p + 12:p + 16], 'big'))
    print('%-22s says %s seconds, %d KB' % (run, ' '.join('%.1f' % x for x in says), len(b) // 1024))
    if b'moof' in found or len(says) != 3 or any(abs(x - want) > .6 for x in says):
        bad.append('%s: the video says %s seconds instead of %.1f, or has no sound, or is in pieces' % (run, says, want))


def tape():
    """The sound of the film is the same for everyone: worked out once here, kept as site/web/reel.aac."""
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get('CHROME') or shutil.which('google-chrome') or shutil.which('chromium'), args=['--no-sandbox'])
        g = b.new_page()
        g.set_content((here / 'docs/index.html').read_text(encoding='utf-8').replace('const hot=window.claude', 'window.the_sound=snd;const hot=window.claude', 1))
        g.wait_for_function('window.the_sound')
        raw = g.evaluate('''async()=>{const b=await the_sound.track(44100),l=b.getChannelData(0),r=b.getChannelData(1),o=new Float32Array(l.length*2);for(let i=0;i<l.length;i++){o[i*2]=l[i];o[i*2+1]=r[i]}const u=new Uint8Array(o.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)}''')
        b.close()
    import base64
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', '44100', '-ac', '2', '-i', '-', '-c:a', 'aac', '-b:a', '128k', '-f', 'adts', str(here / 'site/web/reel.aac')], input=base64.b64decode(raw), check=True)
    print('site/web/reel.aac: %d KB' % ((here / 'site/web/reel.aac').stat().st_size // 1024))


if __name__ == '__main__':
    from playwright.sync_api import sync_playwright
    if '--tape' in sys.argv:
        sys.exit(tape())
    if shots:
        shots.mkdir(parents=True, exist_ok=True)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(here / 'site')))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = 'http://127.0.0.1:%d/' % srv.server_port
    with sync_playwright() as p:
        path = os.environ.get('CHROME') or next(filter(None, map(shutil.which, ('google-chrome', 'chromium', 'chromium-browser'))), None)
        b = p.chromium.launch(executable_path=path, args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
        for small in (False, True):
            size = {'width': 360, 'height': 640} if small else {'width': 390, 'height': 844}
            c = b.new_context(viewport=size, reduced_motion='reduce', device_scale_factor=1)
            c.add_init_script(HOOK)
            for run, data in [] if only else RUNS:
                g = c.new_page()
                g.on('pageerror', lambda e: bad.append('%s: %s' % (run, e)))
                g.goto(url + ('#th' if data['lang'] == 'th' else '#en'))
                g.click('#paste')
                g.wait_for_selector('#sheet:not([hidden])')
                g.fill('#box', json.dumps(data, ensure_ascii=False))
                g.wait_for_selector('#stage')
                g.wait_for_timeout(500)
                walk(g, run + ('-small' if small else ''), data, small)
                g.close()
            # the saved picture on each of the ten cards, with a long name; the odd ones have few kinds, so another shape of graph
            for i, kind in enumerate('code design story content game ask study system learn write'.split() if not small else []):
                for l in ('th', 'en'):
                    others = [k for k in ('ask', 'code', 'design', 'learn', 'write', 'story') if k != kind][:2 + i % 4]
                    data = dict(lang=l, name='Kanokwan Sri' if i % 2 else 'กะทิ', list=['%s thing %d @%d' % (kind, n, n % 12 + 1) for n in range(9 + 12 * (i % 3))] + ['%s other %d @%d' % (k, n, n + 2) for k in others for n in range(2)])
                    g = c.new_page()
                    g.goto(url + '#' + l)
                    g.click('#paste')
                    g.fill('#box', json.dumps(data, ensure_ascii=False))
                    g.wait_for_selector('#stage')
                    for _ in range(40):
                        if g.evaluate("document.getElementById('stage').dataset.page") == 'summary':
                            break
                        g.evaluate("document.getElementById('next').click()")
                        g.wait_for_timeout(100)
                    picture(g, '%s-%s' % (kind, l))
                    if i == 5:
                        g.click('#close')
                        film(g, 'film-' + l, hide=l == 'en')
                    g.close()
            # every kind of page there is, with a name in other letters
            for l in () if only else ('th', 'en'):
                d = read('data/sample.%s.json' % l)
                ends = {x['page']: x for x in d['pages']}
                for name in ('Nina', 'กะทิ', '美咲'):
                    d2 = json.loads(json.dumps(d))
                    d2['pages'] = [ends['cover']] + read('data/stock.%s.json' % l) + [ends[k] for k in ('tease', 'aura', 'summary')]
                    d2['pages'][0]['line'] = own[l]['cover']
                    d2['name'] = name
                    tmp = here / 'out' / 'check.json'
                    tmp.parent.mkdir(exist_ok=True)
                    tmp.write_text(json.dumps(d2, ensure_ascii=False), encoding='utf-8')
                    subprocess.run([sys.executable, 'build.py', str(tmp), str(tmp.with_suffix('.html'))], cwd=here, env=dict(os.environ, AURA_ALL='1'), check=True, capture_output=True)
                    g = c.new_page()
                    g.goto(tmp.with_suffix('.html').as_uri())
                    g.wait_for_timeout(500)
                    walk(g, 'every-%s-%s%s' % (l, name, '-small' if small else ''), dict(lang=l, name=name), small)
                    g.close()
            c.close()
        b.close()
    print('\n'.join(sorted(set(bad))) or 'all words look right')
    sys.exit(bool(bad))
