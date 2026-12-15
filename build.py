# Tạo bản app độc lập (chạy ngoài Claude) từ bản artifact trên Claude.
# Cách dùng: python3 build.py <đường dẫn index.html của bản Claude>
import re, sys

src = sys.argv[1] if len(sys.argv) > 1 else '../planner/index.html'
s = open(src, encoding='utf-8').read()

def r(a, b):
    global s
    assert a in s, 'Không tìm thấy: ' + a[:60]
    s = s.replace(a, b, 1)

# Bỏ các thẻ chỉ dùng trên Claude
s = re.sub(r'<meta name="claude:search"[^>]*>\n?', '', s)
s = re.sub(r'<link rel="artifact-thumbnail"[^>]*>\n?', '', s)
s = re.sub(r'<script type="application/json" id="claude-artifacts-manifest">.*?</script>\n?', '', s)

# PWA: cài lên màn hình chính điện thoại, chạy khi không có mạng
r('<title>', '''<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#0a1424">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" href="icon-192.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Kế hoạch">
<title>''')
s = re.sub(r'<title>.*?</title>', '<title>Kế hoạch cá nhân</title>', s, count=1)

# Ẩn các phần cần Claude
r('</head>', '''<script>document.documentElement.classList.add('std')</script>
<style>
html.std .scan,html.std [data-a="ai"],html.std #cstat,html.std #inst{display:none!important}
.bk{border-top:1px solid var(--line);margin-top:24px;padding-top:24px;padding-bottom:40px}
.bk h2{margin-top:0}
.bk .row{justify-content:flex-start;flex-wrap:wrap}
.bk label.ghost{display:inline-flex;align-items:center;cursor:pointer}
.bk label.ghost input{position:absolute;width:1px;height:1px;opacity:0}
</style>
</head>''')
r('Tạo xong, thời gian đến hạn chót được chia thành các giai đoạn nhỏ, Claude lập kế hoạch cho từng giai đoạn.',
  'Tạo xong, thời gian đến hạn chót được chia thành các giai đoạn nhỏ. Anh thêm các bước cần làm cho từng giai đoạn.')
r("'Chế độ xem này chưa gọi được Claude. Anh tự thêm các bước cho từng giai đoạn.'",
  "'Đã chia giai đoạn. Anh thêm các bước cho từng giai đoạn ở ô Thêm bước.'")
s = s.replace("Lịch hẹn từ Google Calendar hiện xen vào cùng ngày, chỉ đọc. ", "")
r("if(!mp)cstat('Lịch Google chỉ hiện khi mở trang trên Claude.');", "if(!mp)cstat('');")
s = s.replace("'Danh sách đang lưu trên trình duyệt này.'", "'Dữ liệu lưu trên máy này. Nhớ sao lưu định kỳ ở cuối trang.'")

# Sao lưu, khôi phục và service worker
r('</body>', r'''<section class="band bk"><div class="wrap">
  <h2>Sao lưu dữ liệu</h2>
  <p class="note">Bản này lưu dữ liệu ngay trên máy và trình duyệt đang dùng. Anh nên tải tệp sao lưu mỗi tuần, khi đổi máy thì khôi phục từ tệp đó.</p>
  <div class="row"><button type="button" class="pri" id="bkdl">Tải tệp sao lưu</button><label class="ghost">Khôi phục từ tệp<input type="file" id="bkup" accept="application/json,.json"></label></div>
  <p class="note" id="bkst"></p>
</div></section>
<script>
{
const P='viec-ca-nhan-v1',st=m=>document.getElementById('bkst').textContent=m;
document.getElementById('bkdl').addEventListener('click',()=>{
  const o={app:'ke-hoach-ca-nhan',version:1,savedAt:new Date().toISOString(),data:{}};
  for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k&&k.startsWith(P))o.data[k]=localStorage.getItem(k)}
  const d=new Date(),n='ke-hoach-sao-luu-'+d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')+'.json';
  const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(o)],{type:'application/json'}));a.download=n;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1000);
  st('Đã tải tệp '+n+'.');
});
document.getElementById('bkup').addEventListener('change',e=>{
  const f=e.target.files&&e.target.files[0];e.target.value='';if(!f)return;
  f.text().then(t=>{const o=JSON.parse(t);if(!o||o.app!=='ke-hoach-ca-nhan'||typeof o.data!=='object')throw 0;
    Object.entries(o.data).forEach(([k,v])=>{if(k.startsWith(P)&&typeof v==='string')localStorage.setItem(k,v)});
    st('Đã khôi phục. Trang sẽ tải lại.');setTimeout(()=>location.reload(),800)}).catch(()=>st('Tệp không đúng định dạng sao lưu của app.'));
});
if('serviceWorker' in navigator&&location.protocol.startsWith('http'))navigator.serviceWorker.register('sw.js').catch(()=>{});
}
</script>
</body>''')

open('index.html', 'w', encoding='utf-8').write(s)
print('Đã tạo index.html')
