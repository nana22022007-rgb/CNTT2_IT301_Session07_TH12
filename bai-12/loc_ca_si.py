"""Bỏ mọi bài của một ca sĩ khỏi danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    @staticmethod
    def _normalize_artist(artist):
        """Chuẩn hóa tên ca sĩ: xóa khoảng trắng hai đầu và viết hoa chữ cái đầu mỗi từ."""
        return artist.strip().title()

    @staticmethod
    def _extract_artist(song_value):
        """Tách tên ca sĩ (phần thứ ba) từ chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ"."""
        return song_value.split(" - ")[2]

    def add_song(self, code, title, artist):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        norm_code = code.strip().upper()
        norm_title = title.strip()
        norm_artist = self._normalize_artist(artist)
        song_str = f"{norm_code} - {norm_title} - {norm_artist}"

        new_node = Node(song_str)
        if self.head is None:
            # Danh sách đang trống: node mới đồng thời là head và tail
            self.head = new_node
            self.tail = new_node
        else:
            # Nối node mới vào sau tail hiện tại và cập nhật tail trong O(1)
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        return f"Đã thêm: {song_str}"

    def count_by_artist(self, artist):
        """Trả về số bài của ca sĩ artist trong danh sách phát (xem đề, mục 2.2)."""
        norm_artist = self._normalize_artist(artist)
        count = 0
        current = self.head
        while current is not None:
            if self._extract_artist(current.value) == norm_artist:
                count += 1
            current = current.next
        return count

    def remove_by_artist(self, artist):
        """Bỏ mọi bài của ca sĩ artist. Trả về thông báo (xem đề, mục 2.3)."""
        norm_artist = self._normalize_artist(artist)
        # Dùng node giả (dummy) đứng trước head để xử lý đồng nhất việc gỡ ở đầu, giữa và cuối
        dummy = Node(None, self.head)
        prev = dummy
        removed_count = 0

        while prev.next is not None:
            target = prev.next
            if self._extract_artist(target.value) == norm_artist:
                # Bỏ qua node target bằng cách nối trực tiếp prev.next sang target.next
                # Không bước prev lên tiếp vì cần kiểm tra node mới ngay sau đó
                prev.next = target.next
                removed_count += 1
                self.size -= 1
            else:
                # Giữ lại node target và bước prev sang node này
                prev = target

        # Cập nhật lại head từ sau node giả
        self.head = dummy.next
        # Cập nhật lại tail: nếu danh sách rỗng thì tail là None, ngược lại là prev (node cuối cùng)
        self.tail = None if self.head is None else prev

        if removed_count == 0:
            return f"Không có bài nào của {norm_artist}."
        return f"Đã bỏ {removed_count} bài của {norm_artist}."

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        current = self.head
        index = 1
        while current is not None:
            lines.append(f"{index}. {current.value}")
            current = current.next
            index += 1
        return lines


if __name__ == "__main__":
    playlist = ArtistPlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố", "Hoàng Lan"))
    print(playlist.add_song("  zm002 ", " Mưa đêm ", "  hoàng lan "))
    print(playlist.add_song("ZM003", "Đường về nhà", "Minh Khôi"))
    print(playlist.add_song("ZM004", "Phố cũ", "Hoàng Lan"))
    print(playlist.add_song("ZM005", "Gió qua thềm", "Thu An"))
    print(playlist.add_song("ZM006", "Ngày nắng", "Thu An"))
    print("Số bài của Hoàng Lan:", playlist.count_by_artist(" HOÀNG LAN "))
    print(playlist.remove_by_artist("hoàng lan"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.remove_by_artist("Hoàng Lan"))
    print(playlist.remove_by_artist("Thu An"))
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
    print(playlist.add_song("ZM007", "Đêm thành phố", "Minh Khôi"))
    print(playlist.remove_by_artist("minh khôi"))
    for line in playlist.to_lines():
        print(line)
