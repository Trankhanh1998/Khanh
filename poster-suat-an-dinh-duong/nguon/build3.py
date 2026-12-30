import re
s=open('poster.html').read()
logo='<img class="logo" src="logo.png" alt="">'
def clock(h,m,c,bg):
    import math
    ah=math.radians((h%12+m/60)*30);am=math.radians(m*6)
    p=lambda a,r:(60+r*math.sin(a),60-r*math.cos(a))
    t=''.join('<path d="M%.1f %.1fL%.1f %.1f"/>'%(*p(math.radians(i*30),46),*p(math.radians(i*30),40 if i%3 else 36)) for i in range(12))
    return f'<svg class="ck" viewBox="0 0 120 120"><circle cx="60" cy="60" r="54" fill="#fff" stroke="{c}" stroke-width="8"/><g stroke="{c}" stroke-width="3.5" stroke-linecap="round">{t}</g><g stroke="{c}" stroke-linecap="round"><path stroke-width="8" d="M60 60L%.1f %.1f"/><path stroke-width="5" d="M60 60L%.1f %.1f"/></g><circle cx="60" cy="60" r="6" fill="{c}"/></svg>'%(*p(ah,24),*p(am,36))
W=[("i1","An toàn vệ sinh","Chế biến và kiểm soát theo quy định an toàn."),("i2","Cá thể hóa bệnh lý","Phù hợp tình trạng bệnh và nhu cầu dinh dưỡng."),("i3","Phục vụ tiện lợi","Giao suất ăn tận giường bệnh nhanh chóng.")]
D=[("bl","Tăng huyết áp (THA)","Chế độ dinh dưỡng cho<br>người tăng huyết áp."),("re r","Đái tháo đường (ĐTĐ)","Kiểm soát đường huyết<br>hiệu quả cho bệnh nhân."),("pu","Suy thận","Chế độ ăn chuyên biệt<br>cho bệnh lý suy thận."),("og r","Bình thường","Đảm bảo dinh dưỡng<br>cân bằng cho người bệnh.")]
links=''.join(f'<link rel="stylesheet" href="node_modules/@fontsource/mulish/{w}.css">' for w in(500,600,700,800,900))
links+='<link rel="stylesheet" href="node_modules/@fontsource/be-vietnam-pro/700.css">'
html=f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Suất ăn dinh dưỡng</title>{links}<style>
@page{{margin:0}}
@media print{{html,body,.p{{height:2788px!important;overflow:hidden}}}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1240px;height:2790px;font-family:Mulish;color:#23303f;-webkit-print-color-adjust:exact}}
.p{{width:1240px;height:2790px;background:#fff;overflow:hidden;padding:46px 64px 50px;display:flex;flex-direction:column;justify-content:space-between}}
.head{{display:flex;align-items:center;gap:26px;justify-content:center;color:#165892}}
.head svg{{width:130px;height:130px}}
.head b{{display:block;font-weight:900;font-size:42px;line-height:1.2}}
.head span{{display:block;font-weight:800;font-size:33px;margin-top:4px;color:#1f715b}}
h1{{font-weight:900;font-size:97px;line-height:1.17;text-align:center;color:#12283f;white-space:nowrap;letter-spacing:-1.5px}}
.ban{{border-top:7px solid #165892;border-bottom:7px solid #165892;padding:17px 0}}
.ban div{{height:328px;border-radius:30px;border:5px solid #165892;background:url(banner.jpg) center 55%/cover}}
.cream{{background:#fdf5d6;border:3px solid #efcf76;border-radius:22px;padding:22px 20px;text-align:center;font-weight:900;font-size:39px;line-height:1.25;color:#6a360e;white-space:nowrap}}
h2{{font-weight:900;font-size:43px;line-height:1.2;display:flex;align-items:center;gap:16px;margin-bottom:17px}}
h2::before{{content:"";width:15px;height:50px;background:var(--b)}}
.br{{color:#6a360e;--b:#f3bd3a}} .gr{{color:#1f715b;--b:#1f715b}} .nv{{color:#165892;--b:#165892}}
.why{{display:grid;grid-template-columns:repeat(3,1fr);gap:26px}}
.w{{border:3px solid #94a3a0;border-radius:18px;padding:18px 16px 22px;text-align:center}}
.w img{{height:182px;max-width:100%;object-fit:contain;display:block;margin:0 auto 12px}}
.w b{{display:block;font-weight:800;font-size:34px;line-height:1.2;color:#12283f}}
.w p{{font-size:27px;line-height:1.35;font-weight:600;margin-top:6px;text-wrap:balance}}
.diet{{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:20px}}
.d{{border:3px solid;border-radius:18px;padding:20px 26px 20px;min-height:180px}}
.d b{{display:inline-block;color:#fff;font-weight:800;font-size:33px;line-height:1.2;padding:7px 18px 9px;border-radius:13px;white-space:nowrap}}
.d p{{font-size:29px;line-height:1.4;font-weight:700;margin-top:12px}}
.d.r{{text-align:right}}
.bl{{background:#edf5ff;border-color:#bcd6f7}} .bl b{{background:#1f5fc4}} .bl p{{color:#1d3f77}}
.re{{background:#fff0f0;border-color:#f6c5c5}} .re b{{background:#cf2530}} .re p{{color:#7f1d24}}
.pu{{background:#f6efff;border-color:#d9c4f8}} .pu b{{background:#7a35c9}} .pu p{{color:#4b2482}}
.og{{background:#fff6e8;border-color:#f4d3a3}} .og b{{background:#c2500c}} .og p{{color:#6d3411}}
.plate{{position:absolute;left:50%;top:50%;width:236px;height:236px;transform:translate(-50%,-50%);object-fit:contain}}
.time{{display:grid;grid-template-columns:1fr 1fr 270px;gap:22px;align-items:stretch}}
.t{{border:3px solid;border-radius:18px;padding:16px 18px 18px;text-align:center}}
.t .n{{display:flex;align-items:center;justify-content:center;gap:16px;font-weight:900;font-size:43px}}
.ck{{width:78px;height:78px}}
.t strong{{display:block;color:#fff;border-radius:18px;font-weight:900;font-size:78px;line-height:1.16;margin:12px 0 10px;padding-bottom:4px}}
.t p{{font-size:28px;font-weight:700}}
.lu{{background:#fcf3d6;border-color:#a8742f;color:#6a360e}} .lu strong{{background:#6a360e}}
.ch{{background:#dcead9;border-color:#5d8a58;color:#295426}} .ch strong{{background:#295426}}
.time img{{width:100%;height:100%;max-height:268px;object-fit:contain;align-self:center}}
.reg{{position:relative;background:#1f715b;color:#fff;border-radius:18px;padding:36px 380px 38px 36px}}
.reg b{{font-weight:900;font-size:41px;display:flex;align-items:center;gap:14px}} .reg b svg{{width:46px;height:46px}}
.reg p{{font-size:34px;line-height:1.36;font-weight:600;margin-top:8px}}
.reg .pn{{position:absolute;right:26px;bottom:0;top:14px;width:318px;background:#fff3d9;border:4px solid #e0a350;border-bottom:0;border-radius:22px 22px 0 0;overflow:hidden}} .reg .pn img{{position:absolute;left:50%;bottom:-6px;height:96%;transform:translateX(-50%)}}
.msg{{border:4px dashed #1f715b;border-radius:22px;padding:22px 20px 26px;text-align:center;color:#1f715b;position:relative}}
.msg b{{font-weight:900;font-size:43px}} .msg p{{font-size:35px;font-weight:700;color:#23303f;margin-top:4px;white-space:nowrap}}
.msg svg{{position:absolute;left:-26px;top:-34px;width:96px}}
.head .logo{{height:138px;width:auto;flex:none}}
</style></head><body><div class="p">
<div class="head">{logo}<div><b>BỆNH VIỆN ĐA KHOA KHU VỰC CAI LẬY</b><span>KHOA DINH DƯỠNG</span></div></div>
<h1>SUẤT ĂN DINH DƯỠNG</h1>
<div class="ban"><div></div></div>
<p class="cream">DINH DƯỠNG PHÙ HỢP – ĐỒNG HÀNH CÙNG ĐIỀU TRỊ</p>
<section><h2 class="br">VÌ SAO NÊN SỬ DỤNG SUẤT ĂN BỆNH VIỆN?</h2><div class="why">{"".join(f'<div class="w"><img src="{i}.png" alt=""><b>{a}</b><p>{b}</p></div>' for i,a,b in W)}</div></section>
<section><h2 class="gr">CÁC CHẾ ĐỘ ĂN PHỤC VỤ</h2><div class="diet">{"".join(f'<div class="d {c}"><b>{a}</b><p>{b}</p></div>' for c,a,b in D)}<img class="plate" src="i4.png" alt=""></div></section>
<section><h2 class="nv">THỜI GIAN GIAO SUẤT ĂN</h2><div class="time">
<div class="t lu"><div class="n">{clock(10,30,'#6a360e','')}Buổi trưa</div><strong>10H30</strong><p>Giao tận giường lúc 10H30</p></div>
<div class="t ch"><div class="n">{clock(15,30,'#295426','')}Buổi chiều</div><strong>15H30</strong><p>Giao tận giường lúc 15H30</p></div>
<img src="i6.png" alt=""></div></section>
<section><h2 class="gr">HƯỚNG DẪN ĐẶT SUẤT ĂN & THÔNG ĐIỆP</h2><div class="reg"><b><svg viewBox="0 0 48 48"><path d="M24 3l6.500 13.800 15 2-11 10.500 2.800 15L24 37l-13.300 7.300 2.800-15-11-10.500 15-2z" fill="#ffd34d" stroke="#ffd34d" stroke-width="3" stroke-linejoin="round"/></svg>Cách thức đăng ký</b><p>Liên hệ Bác sĩ hoặc Điều dưỡng<br>tại khoa điều trị.</p><div class="pn"><img src="i5.png" alt=""></div></div></section>
<div class="msg"><svg viewBox="0 0 96 90"><path d="M34 4h50a8 8 0 0 1 8 8v30a8 8 0 0 1-8 8H74v12L60 50H34a8 8 0 0 1-8-8V12a8 8 0 0 1 8-8z" fill="#ef6a4c"/><path d="M12 28h46a8 8 0 0 1 8 8v30a8 8 0 0 1-8 8H32L18 87V74h-6a8 8 0 0 1-8-8V36a8 8 0 0 1 8-8z" fill="#ffc93f" stroke="#fff" stroke-width="4"/><path d="M35 66C24 58 20 53 20 47c0-9 11-11 15-3 4-8 15-6 15 3 0 6-4 11-15 19z" fill="#fff"/></svg><b>THÔNG ĐIỆP SỨC KHỎE</b><p>Ăn đúng chế độ – Dinh dưỡng hợp lý – Phục hồi sức khỏe</p></div>
</div></body></html>'''
open('poster-doc.html','w').write(html)
