---
title: "Tải tài liệu miễn phí — checklist & công cụ tính nhớt xe tải"
description: "Tải ngay không cần đăng ký: checklist 10 điểm kiểm tra trước khi thay nhớt xe tải (PDF in được) và công cụ Excel tính số lít nhớt, chu kỳ thay theo tải trọng."
date: 2026-12-10
type: trang-tai-lieu
category: dau-nhot
slug: tai-lieu
tags: [mien-phi, checklist, cong-cu, xe-tai, dau-nhot]
---

# Tải tài liệu miễn phí

Hai tài liệu dưới đây dùng được ngay, **không cần đăng ký, không cần để lại số điện thoại**. Bấm là tải.

## 1. Checklist 10 điểm kiểm tra trước khi thay nhớt xe tải (PDF)

Bản in được khổ A4. Dùng để kiểm tra nhanh trước khi quyết định thay nhớt: que thăm, màu nhớt, mức dầu, tiếng máy, khói xả, mốc km… Gồm cả 6 dấu hiệu phải thay sớm, không đợi đủ km.

**[⬇ Tải checklist (PDF)](/blog/static/tai-lieu/checklist-10-diem-thay-nhot-xe-tai.pdf)**

## 2. Công cụ tính nhớt xe tải (Excel)

Điền 7 ô: quãng đường/tháng, nhóm tải trọng, số xilanh, điều kiện vận hành, ODO hiện tại, ODO lần thay trước, ngày thay trước. Tool tự ra: dung tích mỗi lần thay, chu kỳ km, chu kỳ tháng, số lần thay/năm, số lít cần cho cả năm, ngày tới hạn kế tiếp.

Có thêm sheet **Nhật ký thay nhớt** (40 dòng) và sheet **Bảng chuẩn** ghi rõ nguồn từng con số.

**[⬇ Tải công cụ tính nhớt (Excel)](/blog/static/tai-lieu/cong-cu-tinh-nhot-xe-tai.xlsx)**

> Kết quả trong tool là **ước tính để lên kế hoạch mua nhớt**. Mốc chuẩn cuối cùng luôn là sổ bảo dưỡng của chính chiếc xe.

## Muốn bản đầy đủ?

**Cẩm nang chọn dầu nhớt xe tải (bản 2027)** — 44 trang, gồm bảng đối chiếu API/ACEA, 12 nhóm xe phổ biến ở Việt Nam, cách phát hiện xe có lọc DPF, 10 lỗi mua nhớt hay mắc và 3 kịch bản thương lượng với chủ đội.

**Ra mắt 15/01/2027.** Đăng ký trước để nhận bản đầu tiên và khoá giá 99.000đ (giá chính thức 149.000đ).

[Xem chi tiết cẩm nang →](/blog/cam-nang-chon-dau-nhot-xe-tai)

## Không có tiền cũng không sao

Nếu anh/chị chỉ cần biết **xe mình nên dùng cấp nhớt nào, thay bao nhiêu km** — hai tài liệu trên đã đủ dùng. Cứ dùng, không cần mua gì thêm. Chỉ khi cần so nhiều báo giá, đọc đúng nhãn can, hoặc tự tin thương lượng với nhà cung cấp thì cẩm nang mới đáng tiền.

---

<!-- FORM ĐĂNG KÝ NHẬN CẨM NANG (gửi về Cloudflare Worker, không lộ SĐT/email) -->
<div class="dk-form" style="max-width:640px;margin:24px 0;padding:20px;border:1px solid var(--lightgray);border-radius:12px;background:var(--light);">
  <h3 style="margin-top:0;">Đăng ký nhận bản đầu tiên (giá 99.000đ)</h3>
  <p style="font-size:0.92rem;opacity:.85;">Ra mắt 15/01/2027. Đăng ký trước được nhận trước + khoá giá 99.000đ (giá chính thức 149.000đ). Không cần thanh toán gì hôm nay.</p>
  <form id="dk-form" method="post" action="https://dang-ky.quochoang0202.workers.dev/" style="display:grid;gap:10px;">
    <label>Tên anh/chị <span style="color:#c0392b">*</span>
      <input name="ten" required maxlength="80" placeholder="Nguyễn Văn A" style="width:100%;padding:10px;border:1px solid var(--lightgray);border-radius:8px;background:var(--light);color:var(--dark);">
    </label>
    <label>Số xe / quy mô đội xe
      <input name="so_xe" maxlength="40" placeholder="3 xe / 12 xe" style="width:100%;padding:10px;border:1px solid var(--lightgray);border-radius:8px;background:var(--light);color:var(--dark);">
    </label>
    <label>Loại xe chính
      <select name="loai_xe" style="width:100%;padding:10px;border:1px solid var(--lightgray);border-radius:8px;background:var(--light);color:var(--dark);">
        <option value="">— chọn —</option>
        <option>Xe tải nhẹ dưới 3,5 tấn</option>
        <option>Xe tải trung 3,5–10 tấn</option>
        <option>Xe nặng / ben / đầu kéo</option>
        <option>Nhiều loại</option>
      </select>
    </label>
    <label>Tỉnh / thành đang chạy
      <input name="tinh" maxlength="60" placeholder="Đồng Nai" style="width:100%;padding:10px;border:1px solid var(--lightgray);border-radius:8px;background:var(--light);color:var(--dark);">
    </label>
    <label>Biết đến từ đâu
      <select name="kenh" style="width:100%;padding:10px;border:1px solid var(--lightgray);border-radius:8px;background:var(--light);color:var(--dark);">
        <option value="">— chọn —</option>
        <option>Google</option><option>Zalo</option><option>Facebook</option>
        <option>Người quen giới thiệu</option><option>Khác</option>
      </select>
    </label>
    <label>Muốn nhận gì trước
      <select name="muon_nhan" style="width:100%;padding:10px;border:1px solid var(--lightgray);border-radius:8px;background:var(--light);color:var(--dark);">
        <option>Cả hai tài liệu miễn phí</option>
        <option>Checklist 10 điểm (miễn phí)</option>
        <option>Công cụ tính nhớt Excel (miễn phí)</option>
        <option>Cẩm nang đầy đủ + tư vấn</option>
      </select>
    </label>
    <input type="hidden" name="ref" value="">
    <button type="submit" style="padding:12px 18px;border:0;border-radius:8px;background:#0f62fe;color:#fff;font-weight:600;cursor:pointer;">Đăng ký nhận bản đầu tiên</button>
  </form>
  <p id="dk-msg" style="margin:12px 0 0;font-size:0.92rem;"></p>
</div>
<script>
(function(){
  var f=document.getElementById('dk-form'), m=document.getElementById('dk-msg');
  if(!f) return;
  f.querySelector('input[name="ref"]').value = location.pathname + location.search;
  f.addEventListener('submit', function(e){
    e.preventDefault();
    var data = Object.fromEntries(new FormData(f).entries());
    m.textContent = 'Đang gửi…';
    fetch('https://dang-ky.quochoang0202.workers.dev/', {
      method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(data)
    }).then(function(r){ return r.json(); }).then(function(j){
      if(j.ok){
        m.style.color = '#1e8e3e';
        m.textContent = '✅ Đã ghi nhận (số thứ tự #' + j.thu_tu + '). Anh/chị sẽ được nhận bản đầu tiên trước ngày 15/01/2027. Hai tài liệu miễn phí tải được ngay ở trang Tải tài liệu.';
        f.reset();
      } else {
        m.style.color = '#c0392b';
        m.textContent = '⚠️ ' + (j.error || 'Chưa gửi được') + ' — anh/chị thử lại giúp.';
      }
    }).catch(function(){
      m.style.color = '#c0392b';
      m.textContent = '⚠️ Mất kết nối. Anh/chị thử lại giúp.';
    });
  });
})();
</script>

