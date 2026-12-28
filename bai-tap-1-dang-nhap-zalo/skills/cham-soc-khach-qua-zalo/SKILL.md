---
name: cham-soc-khach-qua-zalo
description: Quy trình đăng nhập Zalo Web trong trình duyệt có sẵn của app Claude Desktop (thẻ Code, công cụ mcp__Claude_Browser__*, không dùng Chrome hay Playwright), kiểm tra màn mã QR an toàn để chủ tài khoản tự quét, mở đúng hội thoại hay nhóm, gửi từng tin có kiểm trước và sau (tên hội thoại, ô nhập, chữ đã duyệt, link không dính dấu câu), tuỳ chọn lưu lịch sử chat và ghi nhật ký. Dùng khi nói «nhắn zalo», «chat với khách qua zalo», «đăng nhập zalo trong claude desktop», «gửi link vào nhóm zalo», «gửi tin zalo cho …». Không dùng khi chỉ đọc và gợi ý trả lời (skill doc-zalo-goi-y-tra-loi), gửi hàng loạt hay dựng bot Zalo.
---

# Chăm sóc khách qua Zalo

> Bản cho học viên CLAUDE MASTER, dựa trên skill `cham-soc-khach-qua-zalo` bản v1.5, 14/12/2026.
> Quy ước đường dẫn: `references/...` tính từ thư mục `skills/cham-soc-khach-qua-zalo/`; `du-lieu-mau/`, `du-lieu-rieng/`, `NHAT-KY-...` tính từ thư mục gói đang mở.

## Luật số 0 — mở Zalo ở đâu
- Khi đọc tin hay gửi tin qua Zalo: luôn mở `https://chat.zalo.me/` trong trình duyệt có sẵn của **app Claude Desktop** (phiên ở **thẻ Code**, dùng bộ công cụ `mcp__Claude_Browser__*`). Không mở bằng Chrome bên ngoài, không dùng Playwright.
- Cách kiểm chỗ chạy (không dùng `ToolSearch` theo từ khoá chung «Claude_Browser» vì công cụ đã nạp sẵn có thể trả «không có»): xem danh sách công cụ đang có — thấy `mcp__Claude_Browser__preview_start`, `tabs_context`, `resize_window`, `javascript_tool`, `computer` là đủ. Chưa thấy thì chạy `ToolSearch` dạng `select:mcp__Claude_Browser__preview_start,mcp__Claude_Browser__tabs_context`. Cả hai cách đều không ra mới dừng và bảo học viên mở lại thẻ Code đúng thư mục gói.

## Luật số 1 — một tab Zalo, một phiên giữ chỗ
Zalo trên web chỉ chạy ở một tab, và tab mở SAU thắng ngay. Tab đang dùng tối lại, hiện «Bạn đang mở Zalo trên một Tab khác hoặc không sử dụng Zalo quá lâu». Vậy chỉ mở Zalo lên là đã ngắt phiên khác, có khi ngắt chính bạn (học viên) đang gõ tin cho khách.
- **Phần luôn làm (không cần Python):** mục 3 (mở `robots.txt`, đọc dấu `sh_singleton_web_app` bằng `javascript_tool`), mục 4 phần «ngừng ngay, không gõ và không gửi tiếp», và mục 5 phần đóng tab Zalo.
- **Công cụ giữ chỗ `zalo_tab.py` (mục 2, các lệnh `occupied`, `who`, `free`, `--self-test`):** chỉ cần khi học viên mở từ hai phiên Claude trở lên cùng dùng Zalo. Máy chưa có Python 3.9 trở lên thì bỏ phần công cụ, vẫn làm phần không cần Python, và dặn học viên chỉ để MỘT phiên Claude dùng Zalo.
- **Cách AI kiểm máy có Python 3.9 trở lên mà không bật hộp cài (CHƯA RÕ — chưa thử trên máy trắng):**
  - Trên Mac: chạy `xcode-select -p` trước. Lệnh báo lỗi thì coi như chưa có Python và **không** gọi `python3` (gọi `python3` khi chưa có công cụ dòng lệnh của Apple sẽ bật hộp hỏi cài). Lệnh chạy được mới kiểm `python3 --version` xem có từ 3.9 trở lên không.
  - Trên Windows: thử `py -3 --version`. Chạy được và từ 3.9 trở lên thì dùng `py -3 -I` thay cho `python3 -I` trong mọi lệnh bên dưới; không được thì coi như chưa có Python.
1. **Chọn một phiên chuyên giữ Zalo.** Nếu mở nhiều phiên Claude thì chọn một phiên lo Zalo; phiên khác cần đọc hay gửi thì nhắn phiên đó: tên hội thoại, việc cần, và đúng câu bạn (học viên) đã duyệt.
2. **Xin chỗ TRƯỚC khi mở (chỉ làm khi máy có Python 3.9 trở lên; chưa có thì bỏ mục này và dặn học viên chỉ để MỘT phiên Claude dùng Zalo):** `python3 -I "<thư mục skill này>/references/zalo_tab.py" take --who "<tên phiên>" --why "<việc>"` (AI thay `<thư mục skill này>` bằng đường dẫn đầy đủ của skill trên máy học viên; trên Windows thay `python3 -I` bằng `py -3 -I`; công cụ cần biến `CLAUDE_CODE_SESSION_ID` nên chỉ chạy trong phiên Claude Code hoặc Claude Desktop thẻ Code).
   - Mã 0: được giữ 10 phút. Cần lâu hơn (đọc nhiều hội thoại, chờ khách trả lời) thì chạy lại `take` trước khi hết giờ, thêm `--minutes`, mỗi lần tối đa 30.
   - Mã 3: phiên khác đang giữ, lệnh in tên và việc của họ. Không mở Zalo. Nhắn phiên đó, hoặc chờ hết giờ ghi trên màn.
3. **Nhìn xem có tab Zalo nào đang chạy không, mà không làm ai bị ngắt (luôn làm, không cần Python):** mở `https://chat.zalo.me/robots.txt` (trang trống cùng địa chỉ, không chạy mã của Zalo), rồi qua `javascript_tool` đọc `localStorage.getItem('sh_singleton_web_app') !== null`.
   - `false`: không ai dùng. Chuyển chính tab đó sang `https://chat.zalo.me/`.
   - `true`: có một tab Zalo không xin chỗ, thường là bạn (học viên) đang tự nhắn. Khi máy có Python 3.9 trở lên: chạy `python3 -I "<thư mục skill này>/references/zalo_tab.py" occupied --who "<tên phiên>"`, việc bạn (học viên) vừa ra lệnh trong chính phiên này thì thêm `--ordered`. Mã 0 thì mở. Mã 4 thì nhường: đóng tab của mình, thử lại sau 15 phút. Nhường hai lần trong một giờ rồi thì lần thứ ba lệnh cho mở. Khi máy chưa có Python: bỏ lệnh `occupied`, hỏi học viên có đang dùng Zalo Web không trước khi mở (nếu đang dùng thì đóng tab và chờ).
4. **Đang làm dở mà tab của mình tối lại:** có người vừa mở Zalo ở chỗ khác. **Ngừng ngay, không gõ và không gửi tiếp** (luôn làm, không cần Python). Khi máy có Python 3.9 trở lên: chạy `python3 -I "<thư mục skill này>/references/zalo_tab.py" who`, rồi làm theo mục 2 hay mục 3; chưa có Python thì bỏ lệnh `who`, hỏi học viên trước khi mở lại. Được mở lại thì bấm «Kích hoạt». Vào lại rồi thì đọc hội thoại xem tin đã đi chưa rồi mới soạn lại.
5. **Xong việc:** luôn đóng tab Zalo (`tabs_close`, không cần Python), rồi chạy `python3 -I "<thư mục skill này>/references/zalo_tab.py" free` khi máy có Python 3.9 trở lên. Không để tab Zalo mở sẵn giữa hai lượt đọc. Quên trả chỗ thì hết giờ là chỗ tự trống.
6. **Chỉ cần xem tin cũ** thì đọc lịch sử đã lưu trên máy (Bước 4), khỏi mở Zalo.
- Bạn (học viên) nhắn bằng điện thoại hay ứng dụng Zalo trên máy tính thì không dính luật này: đó là phiên đăng nhập riêng.
- Có nhiều tài khoản Zalo thì mỗi tài khoản một tệp giữ chỗ: đặt biến `ZALO_TAB_STATE` khác nhau.
- Luật này đã thử bằng hai tab thật; chưa thử trên Windows và chưa thử hai phiên Claude khác nhau tranh nhau trên Zalo thật. Zalo đổi mã thì dấu `sh_singleton_web_app` có thể đổi tên: đang mở Zalo mà đọc ra `false` là dấu đã đổi, báo người giữ skill.
- Lần đầu dùng công cụ giữ chỗ (khi máy có Python 3.9 trở lên), chạy `python3 -I "<thư mục skill này>/references/zalo_tab.py" --self-test`, phải ra «TỰ KIỂM: ĐẠT» (trên Windows thay `python3 -I` bằng `py -3 -I`).

## Bài tập 1: đăng nhập Zalo và gửi link GitHub vào nhóm lớp

Tập bước tối thiểu cho đúng việc của Bài tập 1 (Python không bắt buộc — chỉ cần khi mở nhiều phiên Claude cùng dùng Zalo; không cần Node.js, không lưu lịch sử chat và không đọc tin cũ của nhóm lớp). Chỉ dùng các hàm của bộ gửi (`window.__zs`); **KHÔNG gọi `collect`, `pickTargets`, `runChunk`, `dump`, `findByName`, `showImage`, `loadOlder`, `exportChat`; không quét danh sách hội thoại.**

0. **Kiểm chỗ chạy.** Xem danh sách công cụ đang có: thấy `mcp__Claude_Browser__preview_start`, `tabs_context`, `resize_window`, `javascript_tool`, `computer` là đủ. Chưa thấy thì chạy `ToolSearch` dạng `select:mcp__Claude_Browser__preview_start,mcp__Claude_Browser__tabs_context`. Nạp thêm công cụ hiện khung bằng `ToolSearch` dạng `select:mcp__ccd_view__show_pane`. Cả hai cách đều không ra bộ công cụ trình duyệt thì dừng và bảo học viên mở lại thẻ Code của app Claude Desktop, chọn đúng thư mục gói.
1. **Soát dữ liệu mẫu (bắt buộc) và soạn câu trước khi mở Zalo.**
   - Đọc `du-lieu-mau/tin-nhap-de-soat.txt` và soát từng câu theo luật gửi link (link đứng cuối hoặc thành tin riêng, sau link không có dấu câu, đúng tên miền, không chứa số điện thoại hay thông tin riêng), giải thích từng câu đạt và chưa đạt. Không mở Zalo ở bước tập này.
   - Hỏi học viên dán link hồ sơ GitHub dạng `https://github.com/<ten-nguoi-dung>`. Nếu học viên chưa có tài khoản GitHub: dùng câu `Mình chưa có GitHub` (không tạo tài khoản GitHub hộ, không gõ mật khẩu hộ).
   - Soạn đúng **một câu**: chữ đứng trước, link đứng cuối, sau link không có dấu câu (xem `references/mau-tin-mau.md`), ví dụ: `GitHub của mình: https://github.com/<ten-nguoi-dung>`.
   - Trình đúng câu đó và **chờ học viên gật** mới sang bước 2.
2. **Mở trang Zalo Web.** Trước khi mở: làm Luật số 1 mục 2 khi máy có Python 3.9 trở lên (chưa có Python thì bỏ mục 2 và dặn học viên chỉ để MỘT phiên Claude dùng Zalo), rồi luôn làm Luật số 1 mục 3 bằng cách gọi `preview_start` với `url: https://chat.zalo.me/robots.txt`; chưa được mở thì dừng. Nhìn dấu xong, được mở Zalo thì chuyển CHÍNH thẻ đó sang `https://chat.zalo.me/` bằng `navigate` (không gọi `preview_start` lần nữa: nó mở thẻ thứ hai và thẻ `robots.txt` nằm lại).
   - Công cụ trình duyệt báo cần quyền trang thì gọi `request_access` đúng địa chỉ nó nêu (ví dụ `chat.zalo.me`, hoặc `id.zalo.me` khi trang chuyển hướng), nhờ học viên bấm cho phép trên thẻ hiện ra, rồi thử lại. (`request_access` chỉ gọi khi công cụ báo.)
   - Kiểm tra kết quả `tabs_context`: nếu khung trình duyệt đang ẩn thì gọi `mcp__ccd_view__show_pane` với `pane: "preview"` để hiện khung cho học viên thấy.
   - **Chưa** gọi `resize_window` ở bước này để tránh làm thu nhỏ mã QR.
3. **Kiểm màn mã QR TRƯỚC khi đọc bất kỳ chữ nào trên trang.**
   - Gọi `tabs_context` trước (công cụ này chỉ trả về `origin`, không trả tiêu đề trang).
   - Nếu `origin` khác `chat.zalo.me` (ví dụ `id.zalo.me`): đang ở màn mã QR. Tuyệt đối **không** gọi `get_page_text`, `read_page`, `find`, **không** chụp màn hình, **không** phóng to. Nhờ học viên mở app Zalo trên điện thoại, tự quét mã QR, bấm Đăng nhập trên điện thoại rồi gõ «xong». Mã QR hết hạn thì tải lại trang (khi khung vẫn hiện) để học viên quét lại.
   - Chỉ khi `origin` là `chat.zalo.me`, chạy một lệnh `javascript_tool` duy nhất trả về trạng thái, không in tên tài khoản:
     `(() => { const t = document.title.normalize('NFC'); return {vao: !!document.getElementById('contact-search-input') && !/Đăng nhập/i.test(t), trang: /Đăng nhập/i.test(t) ? 'MAN DANG NHAP' : /Zalo - /.test(t) ? 'DA VAO' : 'KHAC'}; })()`
   - Màn mã QR cũng có tiêu đề mở bằng «Zalo - » («Zalo - Đăng nhập Zalo»), nên chỉ thấy «Zalo - » thì chưa phải đã vào. Trang vừa tải cũng hiện chữ «Đăng nhập» trong lúc tự vào lại (đo 16/12/2026: khoảng 23 giây sau khi tải thì đã vào). Máy vừa khởi động lại thì tiêu đề có thể chỉ là «Zalo» gần một phút trước khi thành «Zalo - <ten>» (đo 21/12/2026: giây thứ 56). Vì vậy trong phút đầu sau khi mở trang, `vao` là `false` thì chờ 10 giây rồi đo lại, dù `trang` là `MAN DANG NHAP` hay `KHAC`; quá 1 phút vẫn `false` mới là chưa đăng nhập.
   - Quá 1 phút mà `vao` vẫn là `false` thì coi như đang ở màn mã QR và không đọc thêm gì trên trang. Khi báo lại trong ô chat, luôn dùng chữ giữ chỗ `<ten>` thay cho tên tài khoản thật.
4. **Sau khi học viên báo «xong».**
   - Chạy lại bước 3 để xác nhận đã vào `Zalo - <ten>`.
   - Chỉ sau khi đã vào được mới gọi `resize_window` cỡ `1400×900` (và gọi lại ở đầu mỗi lượt gửi, vì app có thể đặt lại cỡ khung khi hết lượt).
   - Nếu thấy hộp thoại «đang mở Zalo trên một Tab khác…»: làm theo Luật số 1 mục 4 (ngừng ngay, không gõ không gửi; chạy `zalo_tab.py who` khi máy có Python; được mở lại mới bấm «Kích hoạt»; vào lại rồi thì đọc hội thoại xem tin đã đi chưa rồi mới soạn lại).
   - **Không** bấm «Đồng bộ tin nhắn». Giữ khung trình duyệt hiện suốt lượt.
5. **Nạp bộ đọc và bộ gửi.**
   - Đọc rồi dán nguyên `references/zalo-reader.js` vào một lần gọi `javascript_tool` — phải trả `'zalo-reader ready'`.
   - Đọc rồi dán nguyên `references/zalo-send-helpers.js` (bản v1.3) vào một lần gọi `javascript_tool` — phải trả `'zalo-send-helpers ready'`.
   - Ghi chú minh bạch: bộ hỗ trợ dùng JavaScript để điền và xoá ô tìm, bấm mở đúng hội thoại trong kết quả tìm, đặt con trỏ vào ô nhập, gửi phím Escape vào ô tìm, đọc tiêu đề và chữ trong ô; gõ tin và bấm gửi đi qua công cụ `computer`.
6. **Chạy thử vào hội thoại ghi chú riêng (không có người nhận khác).**
   - Gọi `resize_window` `1400×900` ở đầu bước, **trước** `search` và `openExact` (app trả khung về cỡ cũ khi hết lượt; khung hẹp làm Zalo ẩn cột tin, `openExact` dễ trượt).
   - Hỏi học viên tên đúng của hội thoại ghi chú riêng như hiện trong app Zalo của họ (thường là «My Documents», tên cũ «Cloud của tôi»), rồi gọi `await __zs.search('<tên học viên đưa>')` và `await __zs.openExact('<tên đúng>')`. Không ra đúng một kết quả thì hỏi lại, không đoán và không quét danh sách hội thoại.
   - Gửi thử đúng câu đã duyệt theo đúng thao tác ở bước 7 và đo sau khi gửi ở bước 8: sau phím `Return`, chờ 2–3 giây rồi mới gọi `after()` (cùng `window.__zsBase`). Trạng thái (`state`) phải là «Đã gửi», «Đã nhận» hoặc «Đã xem». Ra «Đang gửi» hay rỗng thì chờ 2–3 giây rồi gọi lại `after()`, tối đa 3 lần; chỉ đọc, không gõ, không bấm gửi lại. Vẫn chưa được hoặc `linkOk()` không ra `ok: true` thì không gõ lại, không bấm gửi lại; nhờ học viên mở đúng hội thoại đó trên điện thoại xem tin đã đến chưa, rồi làm theo lời học viên. Đạt trọn kiểm trước khi gửi và các phép đo sau khi gửi mới sang bước 7.
7. **Tìm nhóm lớp và gửi.**
   - Gọi `resize_window` `1400×900` ở đầu bước, **trước** `search` và `openExact` (app trả khung về cỡ cũ khi hết lượt; khung hẹp làm Zalo ẩn cột tin, `openExact` dễ trượt).
   - Chạy `await __zs.search('CLAUDE MASTER')` rồi đọc `firstLines` (tối đa 8 dòng).
   - Không ra nhóm nào thì hỏi học viên tên chính xác của nhóm; ra từ hai nhóm trở lên thì nhờ học viên chọn đúng một nhóm.
   - Chép nguyên dòng tên vào `await __zs.openExact('<tên nhóm>')`. Kiểm tra kết quả phải có `ok: true`, tiêu đề đúng tên nhóm và chữ gợi ý trong ô nhập có chứa tên nhóm.
   - **Không** gọi `collect`, `pickTargets`, `runChunk`, `dump`, `findByName`, `showImage`, `loadOlder`, `exportChat`.
   - Ngay trước khi gõ, ghi mốc tin hiện có: `window.__zsBase = __zs.lastIds(10)`.
   - Gọi `__zs.focus('<tên nhóm>')`. Nếu báo lỗi `NO MESSAGE BOX`: ở nhóm thường là nhóm chỉ cho trưởng, phó nhóm gửi (chưa đo). AI nới khung `1400×900`, mở lại nhóm, thử một lần; còn lỗi thì tìm nhóm khác có chữ `CLAUDE MASTER` và hỏi học viên chọn; hết nhóm thì dừng và báo học viên.
   - Dùng công cụ `computer`, hành động `type`, gõ đúng câu học viên đã gật.
   - Kiểm trước khi gửi: gọi `__zs.before('<tên nhóm>', '<câu đã duyệt>')` — phải trả `ok: true`. Nếu chữ bị lệch: xoá bằng phím `BackSpace` lặp lại (`repeat` tối đa 100, vì `cmd+a` trên Mac và `ctrl+a` trên Windows có thể không chọn hết chữ trong ô nhập này), kiểm ô rỗng rồi gõ lại. Nếu lệch lần hai, nhắc học viên tạm tắt bộ gõ tiếng Việt rồi gõ lại.
   - Dùng công cụ `computer`, hành động `key`, phím `Return`.
8. **Đo sau khi gửi, ghi nhật ký và trả khung.**
   - Sau phím `Return`, chờ 2–3 giây rồi mới gọi `await __zs.after('<tên nhóm>', '<câu đã duyệt>', window.__zsBase)` (cùng `window.__zsBase`; lưu ý `after()` trả `sent: true` ngay khi thấy tin mới của mình trong 10 tin cuối, không tự xét trạng thái — đo thật 14/12/2026: ngay sau `Return` ra «Đang gửi», khoảng 2,5 giây sau mới ra «Đã nhận»; hàm bỏ qua các tin trong `window.__zsBase`, không kéo tin của người khác vào phiên; nhãn lỗi tiếng Anh trong mã là đoán, chưa đo). Kiểm kết quả có `sent: true`, `failed: false`, ô nhập rỗng và **trạng thái (`state`) phải là «Đã gửi», «Đã nhận» hoặc «Đã xem»**. Ra «Đang gửi» hay rỗng thì chờ 2–3 giây rồi gọi lại `after()`, tối đa 3 lần; chỉ đọc, không gõ, không bấm gửi lại. Vẫn chưa được thì làm như câu nhờ học viên mở điện thoại xem tin ở dưới.
   - Nếu tin có link: gọi `__zs.linkOk('<url>', '<câu đã duyệt>')` phải trả `ok: true` (hàm tự tìm đúng tin của mình trong 10 tin cuối, không đọc link của người khác). Nếu dùng câu `Mình chưa có GitHub` thì bỏ qua phép đo link.
   - `after()` vẫn chưa ra trạng thái hợp lệ sau 3 lần gọi lại, báo lỗi hay `linkOk()` không ra `ok: true` thì không gõ lại, không bấm gửi lại; nhờ học viên mở đúng hội thoại đó trên điện thoại xem tin đã đến chưa, rồi làm theo lời học viên.
   - **Không** gọi `tail(10)` trong bài tập này.
   - Nhờ học viên mở nhóm trên điện thoại kiểm bằng mắt: tin hiện đủ và bấm vào link ra đúng trang hồ sơ GitHub.
   - Gọi `__zs.clearSearch()`, trả khung về cỡ cũ bằng `resize_window` (`preset: desktop`), đóng tab Zalo (và trả chỗ bằng `zalo_tab.py free` khi máy có Python), điền nhật ký vào `du-lieu-rieng/nhat-ky-bai-tap-1.md` theo `NHAT-KY-BAI-TAP-KHUNG-TRONG.md`, rồi báo kết quả gọn (đã gửi 1 tin, kết quả kiểm trước khi gửi và các phép đo sau khi gửi, không dán tên người khác).
   - **Xong bước 8 là xong bài này: báo kết quả rồi dừng. Không tự chuyển sang tư vấn hay chăm sóc khách. Không coi chăm sóc khách qua Zalo là công việc lặp lại của học viên. Học viên muốn làm việc khác thì nhắc mở phiên mới (`Cmd+N` trên Mac, `Ctrl+N` trên Windows) ở thư mục của việc đó.**

---

## Ai làm gì (áp dụng chung cho quy trình chăm sóc)
| Việc | Ai |
|---|---|
| quét mã QR đăng nhập | chủ tài khoản, bằng app Zalo trên điện thoại |
| tìm hội thoại, đọc, soạn nháp, gõ, đo | máy |
| duyệt câu gửi đi | học viên gật đúng câu đó |
| bấm gửi | máy chỉ bấm gửi sau khi học viên gật đúng câu đó và qua đủ bước kiểm ở Bước 6 |

## Bước 1 — Mở và đăng nhập (quy trình chung)
0. Xin chỗ và nhìn xem có ai đang dùng: Luật số 1 mục 2 và mục 3. Chưa được mở thì dừng ở đây.
1. Mở `robots.txt` lần đầu ở bước 0 bằng `preview_start` với `url: https://chat.zalo.me/robots.txt`; nhìn dấu xong, được mở Zalo thì chuyển CHÍNH thẻ đó sang `https://chat.zalo.me/` bằng `navigate` (không gọi `preview_start` lần nữa: nó mở thẻ thứ hai và thẻ `robots.txt` nằm lại). Công cụ trình duyệt báo cần quyền trang thì gọi `request_access` đúng địa chỉ nó nêu, nhờ học viên bấm cho phép trên thẻ hiện ra, rồi thử lại. Chưa nới khung trước khi đăng nhập.
2. Kiểm tra màn mã QR bằng `tabs_context` (chỉ trả `origin`) trước khi chạy bất kỳ lệnh đọc chữ nào. **Không gọi `get_page_text`, không chụp màn hình ở bước này.** Khi `origin` là `chat.zalo.me`, mới kiểm `document.title` và thay tên tài khoản bằng chữ giữ chỗ `document.title.replace(/Zalo - .+/, 'Zalo - <ten>')` trước khi in. Tiêu đề dạng «Zalo - <ten>» kèm ô `#contact-search-input` là đã đăng nhập; tiêu đề có chữ «Đăng nhập» («Zalo - Đăng nhập Zalo») hay chỉ là «Zalo» thì chưa chắc, chờ 10 giây đo lại, quá 1 phút vẫn vậy mới là chưa đăng nhập.
3. Nếu chưa đăng nhập (trang chuyển sang `id.zalo.me`): hiện khung trình duyệt bằng `mcp__ccd_view__show_pane` (`pane: "preview"`, nạp trước qua `ToolSearch`), rồi nhờ học viên tự đăng nhập:
   - **Đường chính — Quét mã QR:** học viên mở app Zalo trên điện thoại, quét mã trên khung và bấm Đăng nhập trên điện thoại, sau đó gõ «xong». Mã QR hết hạn thì tải lại trang (khi khung vẫn hiện) để lấy mã mới rồi quét lại.
   - **Đường phụ (không dùng trong bài tập này) — Nhập cookie từ trình duyệt:** hộp chọn trang mặc định chọn hết mọi trang trong hồ sơ trình duyệt (có thể gồm email, ngân hàng, cổng thanh toán); nếu học viên tự chọn đường này sau này thì phải bỏ «Chọn tất cả», gõ «zalo» vào ô lọc và chỉ tích `zalo.me`.
   - Máy **không** chụp, **không** phóng to, **không** đọc chữ ở màn mã QR hay hộp chọn cookie.
4. Nếu Zalo hiện hộp «Bạn đang mở Zalo trên một Tab khác…»: làm theo Luật số 1 mục 4 (ngừng ngay, không gõ không gửi; chạy `zalo_tab.py who`; được mở lại mới bấm «Kích hoạt»; vào lại rồi thì đọc hội thoại xem tin đã đi chưa rồi mới soạn lại), chờ danh sách hội thoại hiện. Để yên quá lâu cũng ra thông báo này; chỗ vẫn của mình và không có tab nào khác thì bấm. **Không** bấm «Đồng bộ tin nhắn».
5. Sau khi đã đăng nhập, gọi `resize_window` cỡ `1400×900` (khung hẹp dưới khoảng 800 px làm Zalo ẩn cột tin nhắn). Zalo Web trong khung này là một phiên trình duyệt riêng; tắt app hoặc khởi động lại máy có thể xoá cookie đăng nhập tuỳ tuỳ chọn «Keep cookies» trong menu `⋯` của khung.

## Bước 2 — Nạp bộ đọc và bộ gửi
- Dán nguyên `references/zalo-reader.js` vào một lần gọi `javascript_tool`, phải trả `'zalo-reader ready'`.
- Dán nguyên `references/zalo-send-helpers.js` vào một lần gọi `javascript_tool`, phải trả `'zalo-send-helpers ready'`. Mọi hàm gửi nằm trong `window.__zs`.
- Tải lại trang là mất cả hai bộ hàm: phải nạp lại. Chỉ tải lại khi khung trình duyệt đang hiện.

## Bước 3 — Mở đúng hội thoại
1. Đầu mỗi lượt, **trước** `search` và `openExact`: gọi `resize_window` `1400×900` (app trả khung về cỡ cũ khi hết lượt; khung hẹp làm Zalo ẩn cột tin nhắn nên `openExact` dễ trượt).
2. `await __zs.search('<tên>')`: kiểm ô tìm nhận đúng chữ (`valueOk`), đọc `firstLines` (tối đa 8 dòng). Không gõ số điện thoại vào ô tìm khi màn hình đang chia sẻ hay ghi hình.
3. `await __zs.openExact('<tên đúng từng chữ>')`: chỉ mở khi có đúng một kết quả trùng tên. Kiểm `ok: true`, tiêu đề khớp tên và chữ gợi ý ô nhập chứa đúng tên hội thoại.
4. Mở từ kết quả tìm đôi khi làm khung chat dựng thiếu tin cũ: mở hội thoại ghi chú riêng của học viên rồi mở lại, so tin cuối với dòng xem trước.
5. Với nhóm: chọn theo tên đầy đủ; nếu nhiều nhóm chứa cùng từ khoá thì hỏi học viên chọn đúng nhóm.
6. Dùng xong ô tìm thì gọi `__zs.clearSearch()`.

## Bước 4 — Đọc và lưu lịch sử (tuỳ chọn cho chat 1-1; bài tập gửi link không cần)
- Chỉ dùng khi chăm sóc khách hàng 1-1 và cần bối cảnh hội thoại: chạy `await __zalo.loadOlder()` rồi `__zalo.messages(300)` để đọc đủ cách xưng hô và nội dung khách đã trao đổi.
- Lưu lịch sử (tuỳ chọn, cần cài `python3` trên Mac hoặc `py`/`python` trên Windows; không cần Node.js): xuất `JSON.stringify(__zalo.exportChat())` ra tệp tạm rồi chạy từ thư mục gói:
  `python3 skills/cham-soc-khach-qua-zalo/references/save_zalo_chat.py --file <tệp tạm> --ra du-lieu-rieng/zalo/lich-su-chat`
  (Trên Windows, thay `python3` bằng `py` nếu máy dùng trình khởi chạy Python mặc định.)
- Tệp lịch sử chứa mã định danh Zalo (`uid`) và lời người thật: chỉ để trong `du-lieu-rieng/zalo/lich-su-chat`, không đăng lên mạng và không dán lên màn hình chia sẻ. Trên Windows, lưu trong thư mục riêng của tài khoản máy tính vì cơ chế phân quyền tệp khác macOS.

## Bước 5 — Soạn tin
- Nhịp và giọng (skill `tu-van-ban-hang-minh-bach`: nếu có thì kết hợp, tuỳ chọn): mỗi tin một câu ngắn, mỗi lần tối đa 2 tin rồi chờ; giữ đúng cách xưng hô theo lịch sử trò chuyện; không hỏi lại điều khách đã nói.
- Luật gửi link: link luôn đứng cuối tin hoặc đứng thành một tin riêng; ngay sau link là hết tin hoặc xuống dòng. Đã đo: dấu phẩy dính sau link làm người nhận bấm ra trang lỗi (06/12/2026). Dấu chấm, ngoặc, chấm hỏi: chưa đo, cứ tránh.
- Xem thêm mẫu câu ở `references/mau-tin-mau.md`. Luôn trình học viên đúng câu sẽ gửi và chờ học viên gật.

## Bước 6 — Gửi từng tin, kiểm trước và sau
1. Gọi `resize_window` `1400×900` ở đầu mỗi lượt gửi.
2. Với hội thoại 1-1: ghi `__zs.lastIds()` lúc soạn; ngay trước khi gõ, gọi lại — nếu có tin mới hơn thì đọc trước rồi soạn lại nếu cần. **Ngoại lệ cho nhóm đông:** tin đăng link cố định không phụ thuộc tin nhắn của người khác thì không soạn lại khi nhóm có tin mới. Ngay trước khi gõ, luôn lưu `window.__zsBase = __zs.lastIds(10)`.
3. Gọi `__zs.focus('<tên>')`: kiểm đúng hội thoại, ô nhập rỗng, con trỏ ở cuối ô. Nếu báo `NO MESSAGE BOX` ở nhóm thì xử lý theo quy tắc mục «Bẫy đã gặp».
4. Gõ bằng công cụ `computer`, hành động `type`. Tin nhiều dòng: bấm `shift+Return`, chờ 1 giây rồi mới gõ dòng kế.
5. Kiểm trước khi gửi: gọi `__zs.before('<tên>', '<câu đã duyệt>')` — chữ trong ô nhập phải trùng từng chữ. Nếu lệch: xoá bằng phím `BackSpace` lặp lại (`repeat` tối đa 100; cả `cmd+a` trên Mac và `ctrl+a` trên Windows có thể không chọn được chữ trong khung này), kiểm ô rỗng rồi gõ lại. Lệch lần hai thì nhắc học viên tắt bộ gõ tiếng Việt rồi thử lại.
6. Gọi `computer`, hành động `key`, phím `Return` (máy chỉ bấm gửi sau khi học viên đã gật đúng câu đó).
7. Đo sau khi gửi: sau phím `Return`, chờ 2–3 giây rồi mới gọi `await __zs.after('<tên>', '<câu đã duyệt>', window.__zsBase)` (cùng `window.__zsBase`; `after()` trả `sent: true` ngay khi thấy tin mới của mình trong 10 tin cuối, không xét trạng thái — đo thật 14/12/2026: ngay sau `Return` ra «Đang gửi», khoảng 2,5 giây sau mới ra «Đã nhận»). Kiểm `sent: true`, `failed: false`, ô nhập rỗng và **trạng thái (`state`) phải là «Đã gửi», «Đã nhận» hoặc «Đã xem»** (nhãn lỗi tiếng Anh trong mã là đoán, chưa đo). Ra «Đang gửi» hay rỗng thì chờ 2–3 giây rồi gọi lại `after()`, tối đa 3 lần; chỉ đọc, không gõ, không bấm gửi lại. Vẫn chưa được thì không gõ lại, không bấm gửi lại; nhờ học viên mở đúng hội thoại đó trên điện thoại xem tin đã đến chưa, rồi làm theo lời học viên.
8. Nếu tin có link: gọi `__zs.linkOk('<url>', '<câu đã duyệt>')` phải trả `ok: true`.
9. Gửi từng tin một: đo xong tin này mới gõ tin tiếp theo.
10. Khi chờ khách trả lời trong hội thoại 1-1: gọi lặp `await __zs.waitReply('<tên>', 33000)`.

## Bước 7 — Ghi sổ và trả khung
- Lưu nhật ký tách hai trường hợp: làm Bài tập 1 lưu tại `du-lieu-rieng/nhat-ky-bai-tap-1.md` (theo `NHAT-KY-BAI-TAP-KHUNG-TRONG.md`); chăm sóc thường lưu trong `du-lieu-rieng/zalo/` (theo `references/mau-nhat-ky-cham-soc.md`).
- Báo kết quả gọn trong ô chat; nếu đang chia sẻ màn hình thì chỉ đọc số lượng và trạng thái, không in tên người hay số điện thoại.
- Trả khung trình duyệt về cỡ mặc định bằng `resize_window` (`preset: desktop`).
- Đóng tab Zalo rồi trả chỗ: `zalo_tab.py free` (Luật số 1 mục 5).

## Bẫy đã gặp
- **Gửi liền hai câu khi khung hẹp:** câu sau có thể rơi mất mà không báo lỗi. Luôn nới khung `1400×900` ở đầu lượt gửi và đo sau từng tin.
- **Dấu câu dính sau link:** đã đo: dấu phẩy dính sau link làm người nhận bấm ra trang lỗi (06/12/2026). Dấu chấm, ngoặc, chấm hỏi: chưa đo, cứ tránh. Luôn để link đứng cuối câu hoặc thành tin riêng.
- **Gõ ngay sau `shift+Return`:** Zalo Web dễ nuốt phần chữ ở dòng mới. Chờ khoảng 1 giây sau khi xuống dòng mới gõ tiếp.
- **Mở hội thoại từ ô tìm bị thiếu tin:** khung chat đôi khi hiện tin cũ chưa cập nhật. Mở hội thoại ghi chú riêng rồi mở lại, so tin cuối với dòng xem trước.
- **Tải lại trang khi khung trình duyệt đang ẩn:** trang có thể đứng ở trạng thái «Đang đăng nhập...» khoảng 3 phút. Giữ khung hiện suốt lượt và chỉ tải lại khi khung đang hiện.
- **Lỗi `NO MESSAGE BOX` ở nhóm:** ở nhóm thường là nhóm chỉ cho trưởng, phó nhóm gửi (chưa đo). AI nới khung `1400×900`, mở lại nhóm, thử một lần; còn lỗi thì tìm nhóm khác có chữ `CLAUDE MASTER` và hỏi học viên chọn; hết nhóm thì dừng và báo học viên.
- **App hoặc máy khởi động lại:** bộ đọc và bộ gửi trên trang sẽ mất, và phiên Zalo Web có thể bị đăng xuất tuỳ cài đặt «Keep cookies». Cần đăng nhập lại và nạp lại cả hai tệp JS.
- **Hộp nhập cookie mặc định chọn tất cả:** hộp nhập cookie từ trình duyệt ngoài mặc định tích toàn bộ mọi trang đã lưu (có thể gồm email, ngân hàng, cổng thanh toán). Nếu dùng đường này về sau, luôn bỏ «Chọn tất cả», lọc «zalo» và chỉ tích `zalo.me`.
- **Bộ gõ tiếng Việt đổi chữ khi máy gõ (chưa đo):** Unikey, EVKey hay bộ gõ Telex có thể làm biến chữ trong link (nhất là cặp chữ trùng hay chữ `w`). Phép đo `before()` sẽ phát hiện lệch; tắt bộ gõ tiếng Việt rồi gõ lại.
- **Zalo để giao diện tiếng Anh (chưa đo):** nhãn báo lỗi tiếng Anh trong `after()` mới là đoán, chưa đo, và một số hàm của `zalo-reader.js` (`ageMinutes`, `switchTab`, `peerUid`) dựa vào nhãn tiếng Việt. Dùng giao diện tiếng Việt và luôn tự kiểm bằng mắt trên điện thoại.
- **Gọi `after()` ngay sau phím `Return`:** `after()` trả `sent: true` ngay khi thấy tin của mình trong 10 tin cuối, không xét trạng thái (đo thật 14/12/2026: ngay sau `Return` ra «Đang gửi», khoảng 2,5 giây sau mới ra «Đã nhận»). Sau phím `Return`, chờ 2–3 giây rồi mới gọi `after()` (cùng `window.__zsBase`). Trạng thái (`state`) phải là «Đã gửi», «Đã nhận» hoặc «Đã xem». Ra «Đang gửi» hay rỗng thì chờ 2–3 giây rồi gọi lại `after()`, tối đa 3 lần; chỉ đọc, không gõ, không bấm gửi lại. Vẫn chưa được thì nhờ học viên mở đúng hội thoại đó trên điện thoại xem tin đã đến chưa.
- **Mở hội thoại bằng `openExact` bị trượt:** Mỗi lệnh `javascript_tool` chỉ mở một hội thoại. `openExact` ra `ok: false` thì gọi lại một lần ở lệnh riêng, rồi mới hỏi học viên. (đo 14/12/2026)
- **Chạy chồng nhiều lệnh đọc cùng lúc:** mỗi lần chỉ gọi một lệnh `javascript_tool`, chờ trả kết quả xong mới gọi lệnh kế tiếp.
- **Bộ nhớ dán (clipboard):** nếu trình duyệt báo trang vừa ghi vào bộ nhớ dán, nhắc học viên kiểm lại trước khi dán ra chỗ công khai.

## references/
| Tệp | Là gì |
|---|---|
| `zalo-send-helpers.js` | bộ gửi `window.__zs` bản v1.3: tìm, mở đúng tên, kiểm trước và sau khi gửi trong 10 tin cuối, đo link, chờ trả lời |
| `zalo-reader.js` | bộ đọc `window.__zalo` đã gỡ dữ liệu riêng, nằm ngay trong `references/` của gói |
| `save_zalo_chat.py` | bộ lưu lịch sử chat ra JSON vào `du-lieu-rieng/zalo/lich-su-chat` (tuỳ chọn, cần Python; bài tập không dùng) |
| `mau-tin-mau.md` | hai khuôn câu mẫu cho bài tập và luật đặt link |
| `mau-nhat-ky-cham-soc.md` | khuôn nhật ký chăm sóc với ví dụ minh hoạ |
| `zalo_tab.py` | giữ chỗ tab Zalo cho mọi phiên trên máy: `take`, `occupied`, `free`, `who`; `--self-test` phải ra «TỰ KIỂM: ĐẠT» |
