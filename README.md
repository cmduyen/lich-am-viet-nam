# 🌙 Lịch Âm Việt Nam (.ics)

[Tiếng Việt](README.md) · [English](README.en.md)

[![Dùng ngay](https://img.shields.io/badge/Web_Tool-cmduyeen.tech-9E525E?style=flat-square)](https://cmduyeen.tech/tools/lich-am/)
[![Update Lunar Calendars](https://github.com/cmduyen/lich-am-viet-nam/actions/workflows/main.yml/badge.svg)](https://github.com/cmduyen/lich-am-viet-nam/actions/workflows/main.yml)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-4D627A?style=flat-square)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-4F654B?style=flat-square)](LICENSE)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-cmduyeen-9E525E?style=flat-square)](https://ko-fi.com/cmduyeen)

[![cmduyeen — lich-am-viet-nam](assets/serein-banner.svg)](https://cmduyeen.tech/tools/lich-am/)

> **Lịch Âm Việt Nam miễn phí (.ics) chuẩn múi giờ GMT+7** cho Google Calendar, Apple Calendar và Outlook. Không cần cài app ngoài — mở **[Web Tool tại cmduyeen.tech](https://cmduyeen.tech/tools/lich-am/)** để tra cứu Âm ↔ Dương, thêm ngày giỗ/sinh nhật âm lịch, hoặc dán **1 link `.ics`** bên dưới để tự động cập nhật hằng năm.

![Lịch âm Việt Nam](assets/lunar-calendar-cover.png)

---

## Dùng ngay

* **Web Tool (không cần cài đặt):** [cmduyeen.tech/tools/lich-am](https://cmduyeen.tech/tools/lich-am/)
* **Blog & Công cụ khác:** [cmduyeen.tech/tools](https://cmduyeen.tech/tools/)

---

## Đăng ký lịch tự động qua URL

Sao chép **một** đường dẫn `.ics` phù hợp và dán vào ứng dụng lịch mặc định trên máy:

**1. Tối giản (Ngày lễ Âm/Dương, Tết, Mùng 1 & Rằm)**

* Tiếng Việt:
```text
https://raw.githubusercontent.com/cmduyen/lich-am-viet-nam/main/output/viet_lunar_minimal_latest.ics
```
* English:
```text
https://raw.githubusercontent.com/cmduyen/lich-am-viet-nam/main/output/viet_lunar_en_minimal_latest.ics
```

**2. Đầy đủ hằng ngày (365 ngày âm lịch + ngày lễ)**

* Tiếng Việt:
```text
https://raw.githubusercontent.com/cmduyen/lich-am-viet-nam/main/output/viet_lunar_latest.ics
```
* English:
```text
https://raw.githubusercontent.com/cmduyen/lich-am-viet-nam/main/output/viet_lunar_en_latest.ics
```

> Chỉ nên đăng ký **một link** để tránh trùng sự kiện mỗi ngày. Hãy dùng tính năng **Đăng ký từ URL (Subscribe)** thay vì tải file tĩnh để lịch tự cuốn chiếu sang năm mới.

---

## Cài đặt nhanh

* **Google Calendar:** Mở [Google Calendar](https://calendar.google.com/) trên máy tính → cạnh **Lịch khác**, nhấn **+ → Từ URL** → dán link → **Thêm lịch** (tự đồng bộ sang điện thoại).
* **Apple Calendar (iPhone / Mac):** **Lịch → Thêm lịch đã đăng ký** (hoặc **File → New Calendar Subscription...** trên Mac) → dán link → **Đăng ký**.
* **Outlook:** Mở [Outlook Web](https://outlook.live.com/calendar/) → **Add calendar → Subscribe from web** → dán link → **Import**.

![Lịch âm tiếng Việt trong Google Calendar](assets/screenshots/google-calendar-vi.png)

---

## Tính năng cốt lõi

* **Chuẩn thiên văn Việt Nam (UTC+7):** Tính từ điểm Sóc và Tiết khí theo giờ Việt Nam, tránh lệch 1 ngày so với lịch Trung Quốc (UTC+8). Hỗ trợ **1900–2099**.
* **27 dịp lễ âm – dương phổ biến:** Tết Nguyên Đán, Giỗ Tổ Hùng Vương, Phật Đản, Vu Lan, Trung Thu, Ông Công Ông Táo... Xem [danh mục ngày lễ](docs/HOLIDAYS.md).
* **Sạch & An toàn:** Mỗi ngày tối đa 1 sự kiện cả ngày, không quảng cáo, không spam thông báo; CI kiểm tra allowlist nội dung và khóa dependency bằng hash.

---

## Tự chạy bằng Python (Tùy chọn)

```powershell
python -m pip install --require-hashes -r requirements.txt
python generate_all.py --if-needed
```

Thêm ngày giỗ/sinh nhật riêng theo [mẫu JSON](examples/holidays.json):

```powershell
python main.py --language vi --custom-holidays .local/holidays.json
```

Xem thêm tài liệu kỹ thuật: [tự động hóa](docs/AUTOMATION.md), [vận hành](docs/OPERATIONS.md) và [phát hành](docs/RELEASE.md).

---

## Đóng góp & Giấy phép

* [@cmduyen](https://github.com/cmduyen) — Khởi tạo & phát triển dự án
* [@DevSecNinja](https://github.com/DevSecNinja) — Đề xuất bản tiếng Anh, feed tối giản & tăng cường bảo mật chuỗi cung ứng

Phát triển bởi **[cmduyeen](https://cmduyeen.tech/)** · Mã nguồn mở **[MIT](LICENSE)** · Nếu hữu ích, bạn có thể mời mình 1 ly cà phê tại **[Ko-fi](https://ko-fi.com/cmduyeen)**.
