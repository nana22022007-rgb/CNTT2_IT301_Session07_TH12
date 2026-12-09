# Phân tích và thiết kế: bỏ mọi bài của một ca sĩ

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title, artist)` | `code: str`, `title: str`, `artist: str` | Chuỗi `str` dạng `"Đã thêm: <MÃ_BÀI> - <TÊN_BÀI> - <CA_SĨ>"` sau khi thêm node vào cuối danh sách trong O(1). | **Bẫy 1 (tên không thống nhất / dư khoảng trắng):** chuẩn hóa `code.strip().upper()`, `title.strip()`, `artist.strip().title()`, trả về đúng chuỗi chuẩn (vd: `"Đã thêm: ZM002 - Mưa đêm - Hoàng Lan"`).<br>**Bẫy 3 & Bẫy 4 (thêm sau khi bỏ cuối hoặc bỏ hết danh sách):** thêm đúng sau `tail` mới (hoặc làm `head`/`tail` mới khi danh sách vừa rỗng) và trả về `"Đã thêm: ..."`. |
| `count_by_artist(artist)` | `artist: str` | Số nguyên `int` >= 0 là số bài hát của ca sĩ `artist` hiện có trong danh sách. | **Bẫy 1:** chuẩn hóa `artist.strip().title()` trước khi so sánh nên `" HOÀNG LAN "`, `"hoàng lan"`, `"Hoàng Lan"` cho cùng kết quả.<br>**Bẫy 4 & Bẫy 5 (danh sách trống hoặc ca sĩ không có bài nào):** trả về `0`. |
| `remove_by_artist(artist)` | `artist: str` | Chuỗi `str` dạng `"Đã bỏ <k> bài của <CA_SĨ>."` với `<k>` là số bài đã gỡ (`k >= 1`) và `<CA_SĨ>` là tên đã chuẩn hóa. | **Bẫy 1:** chuẩn hóa tên ca sĩ trước khi lọc và dùng tên chuẩn trong thông báo.<br>**Bẫy 2 (nhiều bài liền nhau, kể cả ở đầu):** gỡ hết không sót bài nào, cập nhật đúng `head`, trả về `"Đã bỏ <k> bài của <CA_SĨ>."`.<br>**Bẫy 3 (bỏ các bài ở cuối):** lùi `tail` về node cuối còn lại (`tail.next is None`), trả về `"Đã bỏ <k> bài của <CA_SĨ>."`.<br>**Bẫy 4 (bỏ toàn bộ danh sách):** `head = None`, `tail = None`, `size = 0`, trả về `"Đã bỏ <n> bài của <CA_SĨ>."`.<br>**Bẫy 5 (ca sĩ không có bài nào / danh sách rỗng):** danh sách giữ nguyên, trả về `"Không có bài nào của <CA_SĨ>."`. |
| `to_lines()` | Không có tham số | `list[str]` gồm các chuỗi đánh số từ 1: `["1. <value_1>", "2. <value_2>", ...]`. | **Bẫy 4 & danh sách rỗng:** trả về `["Danh sách phát đang trống."]`. |

## 2. Giải pháp cho remove_by_artist

- **Node cần giữ khi duyệt:** Trong danh sách liên kết đơn, để gỡ một node `target`, ta phải sửa liên kết `next` của node đứng ngay trước nó. Vì vậy khi duyệt ta giữ con trỏ `prev` (node đứng trước node đang xét `target = prev.next`). Để không phải tách riêng trường hợp gỡ ở đầu danh sách, ta tạo một node giả `dummy = Node(None, self.head)` đứng trước `head` và khởi tạo `prev = dummy`.
- **Sau khi gỡ một node, con trỏ duyệt có bước tiếp không? Vì sao?** **Không.** Khi `target = prev.next` khớp tên ca sĩ, ta nối thẳng `prev.next = target.next` để loại `target` khỏi danh sách và giữ nguyên `prev` tại chỗ. Lý do: lúc này `prev.next` đã trỏ sang node liền sau `target`; nếu bước `prev` lên tiếp thì node liền sau đó sẽ bị bỏ qua không được kiểm tra, dẫn đến sót bài khi có nhiều bài của cùng một ca sĩ đứng liền nhau (Bẫy 2). Ta chỉ bước `prev = target` khi **giữ lại** node `target`.
- **Cách xử lý các bài ở đầu danh sách:** Nhờ đặt node giả `dummy` đứng trước `self.head` (`dummy.next = self.head`), các bài ở đầu danh sách (kể cả khi nhiều bài đầu liên tiếp đều cần gỡ) đều có node đứng trước là `prev = dummy`. Khi gỡ, `dummy.next` tự động dịch sang bài kế tiếp. Sau khi vòng lặp kết thúc, ta cập nhật lại `self.head = dummy.next` (nếu bỏ hết danh sách thì `dummy.next` là `None`, nên `self.head` cũng tự động bằng `None`).
- **Nơi xác định lại `tail`:** Xác định ngay sau khi vòng lặp `while prev.next is not None` kết thúc. Tại thời điểm dừng, `prev.next` chắc chắn là `None`, nghĩa là:
  - Nếu danh sách còn ít nhất 1 bài (`self.head is not None`), `prev` đang đứng đúng ở node cuối cùng còn lại -> gán `self.tail = prev` (và `self.tail.next` đã là `None`).
  - Nếu danh sách đã rỗng (`self.head is None`, `prev` vẫn đứng ở `dummy`), gán `self.tail = None`.

## 3. Chạy tay: bỏ các bài của Hoàng Lan trên ví dụ sáu bài

Danh sách ban đầu (`size = 6`, `head = ZM001`, `tail = ZM006`):
`ZM001 (Hoàng Lan) -> ZM002 (Hoàng Lan) -> ZM003 (Minh Khôi) -> ZM004 (Hoàng Lan) -> ZM005 (Thu An) -> ZM006 (Thu An)`

Khởi tạo: `dummy -> ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005 -> ZM006`, `prev = dummy`, `removed_count = 0`.

| Bước | Con trỏ duyệt đang ở (`prev`) | Node đang xét (`prev.next`) | Gỡ hay giữ | Danh sách sau bước này |
|---|---|---|---|---|
| 1 | `dummy` | `ZM001` (Hoàng Lan) | **Gỡ** (`dummy.next = ZM002`, giữ nguyên `prev = dummy`, `removed_count = 1`, `size = 5`) | `ZM002 -> ZM003 -> ZM004 -> ZM005 -> ZM006` |
| 2 | `dummy` | `ZM002` (Hoàng Lan) | **Gỡ** (`dummy.next = ZM003`, giữ nguyên `prev = dummy`, `removed_count = 2`, `size = 4`) | `ZM003 -> ZM004 -> ZM005 -> ZM006` |
| 3 | `dummy` | `ZM003` (Minh Khôi) | **Giữ** (bước `prev = ZM003`) | `ZM003 -> ZM004 -> ZM005 -> ZM006` |
| 4 | `ZM003` | `ZM004` (Hoàng Lan) | **Gỡ** (`ZM003.next = ZM005`, giữ nguyên `prev = ZM003`, `removed_count = 3`, `size = 3`) | `ZM003 -> ZM005 -> ZM006` |
| 5 | `ZM003` | `ZM005` (Thu An) | **Giữ** (bước `prev = ZM005`) | `ZM003 -> ZM005 -> ZM006` |
| 6 | `ZM005` | `ZM006` (Thu An) | **Giữ** (bước `prev = ZM006`) | `ZM003 -> ZM005 -> ZM006` |

**Kết thúc vòng lặp** (`prev = ZM006`, `prev.next is None`):
- Cập nhật `head = dummy.next` = `ZM003`.
- Cập nhật `tail = prev` = `ZM006` (`tail.next` là `None`).
- `size = 3`, `removed_count = 3` -> trả về `"Đã bỏ 3 bài của Hoàng Lan."`.

## 4. Mã giả của remove_by_artist

```text
HÀM remove_by_artist(artist):
    norm_artist ← artist.strip().title()
    dummy ← Node(None, self.head)
    prev ← dummy
    removed_count ← 0

    TRONG KHI prev.next KHÁC None:
        target ← prev.next
        ca_si_hien_tai ← tách phần thứ 3 của target.value theo " - "

        NẾU ca_si_hien_tai == norm_artist:
            prev.next ← target.next      // gỡ trực tiếp target, không bước prev
            removed_count ← removed_count + 1
            self.size ← self.size - 1
        NGƯỢC LẠI:
            prev ← target                // giữ lại target và bước tiếp

    self.head ← dummy.next
    NẾU self.head LÀ None:
        self.tail ← None
    NGƯỢC LẠI:
        self.tail ← prev

    NẾU removed_count == 0:
        TRẢ VỀ "Không có bài nào của " + norm_artist + "."
    TRẢ VỀ "Đã bỏ " + removed_count + " bài của " + norm_artist + "."
```

## 5. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | O(1) | Có con trỏ `tail`, chỉ tạo 1 node mới, nối `tail.next = new_node` và cập nhật `tail`, `size` mà không cần duyệt danh sách. |
| `count_by_artist` | O(n) | Duyệt tuần tự qua toàn bộ `n` node từ `head` đến `None` đúng một lần để đếm. |
| `remove_by_artist` | O(n) | Duyệt qua toàn bộ `n` node đúng một lần bằng con trỏ `prev`; mỗi bước kiểm tra và cập nhật liên kết `next` chỉ tốn O(1). |
| `to_lines` | O(n) | Duyệt qua toàn bộ `n` node từ `head` đến `None` để tạo chuỗi đánh số và đưa vào danh sách kết quả. |

Cách "tìm và bỏ một bài" lặp lại nhiều lần tốn **O(n²)** trong trường hợp xấu nhất, vì mỗi lần gỡ một bài phải duyệt lại từ đầu danh sách `head` tốn tối đa O(n); nếu có nhiều bài của ca sĩ đó (xấu nhất là `n` bài, hoặc `n/2` bài nằm ở nửa sau danh sách), số bước duyệt tích lũy sẽ là `n + (n - 1) + ... + 1 = n(n + 1)/2 = O(n²)`, chậm hơn rất nhiều so với duyệt một lần O(n).
