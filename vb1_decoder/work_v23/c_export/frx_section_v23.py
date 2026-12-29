# --- FRX 記錄序列化 / 解析（v23-C）-----------------------------------
# 格式證據（公開文件 + 語料真專案對照，見 report.md）：
# - VB2/VB3 文字 FRM：u32 payload 長度 + payload，參照不加引號
#   （SCROLL-1.FRM Icon = SCROLL-1.FRX:0000，FRX 首 u32=766=ICO
#   長度、檔長 770）。
# - VB6 內建 Picture/Icon/DragIcon：u32(len+8) + 'lt\0\0' +
#   u32(len) + payload，參照加引號（OLE picture stream 形式，
#   公開 FRX 結構討論多例一致：GIF/BMP 12-byte 表頭）。
# - VB6 自訂控制項圖片（PropertyBag StdPicture）：u32(16+len) +
#   StdPicture CLSID + payload（推定：長度語意未經 IDE 實測）。
# - VB6 多行 TextBox.Text：u8 長度（>=255 時 0xFF + u16）+ 位元組。
# - Caption 等長字串：u32 長度 + 位元組（VBLM VBCaption 形式）。
# - ListBox/ComboBox List：u16 計數 + u16 最長項 + 逐項
#   u16 長度 + 位元組（VBLM VBList 形式）。
# - ItemData：u16 計數 + i32 逐項（推定，無公開證據、語料無值）。
_EXP_STDPICTURE_CLSID = bytes.fromhex(
    "0452e30b918fce119de300aa004bb851")  # {0BE35204-8F91-11CE-...}


def _exp_frx_record_picture(payload, target_vb6, custom=False):
    """圖片 payload -> (記錄位元組, kind)。"""
    payload = bytes(payload)
    if not target_vb6:
        return struct.pack("<I", len(payload)) + payload, "vb23-picture"
    if custom:
        return (struct.pack("<I", 16 + len(payload))
                + _EXP_STDPICTURE_CLSID + payload), "vb6-stdpicture"
    return (struct.pack("<III", len(payload) + 8, 0x746C,
                        len(payload)) + payload), "vb6-picture-lt"


def _exp_frx_record_string(data, kind):
    """字串位元組 -> (記錄, kind)；kind=text/caption。"""
    data = bytes(data)
    if kind == "text":
        if len(data) < 255:
            return bytes([len(data)]) + data, "vb6-text"
        return b"\xff" + struct.pack("<H", len(data)) + data, "vb6-text"
    return struct.pack("<I", len(data)) + data, "caption-string"


def _exp_frx_record_list(items):
    """List 項目（bytes 清單）-> (記錄, kind)。"""
    items = [bytes(i) for i in items]
    out = [struct.pack("<HH", len(items),
                       max((len(i) for i in items), default=0))]
    for i in items:
        out.append(struct.pack("<H", len(i)) + i)
    return b"".join(out), "list"


def _exp_frx_record_itemdata(values):
    """ItemData（int 清單）-> (記錄, kind)；格式推定。"""
    return (struct.pack("<H", len(values))
            + b"".join(struct.pack("<i", int(v)) for v in values),
            "itemdata")


def parse_frx_record(data, offset, kind):
    """解析單筆 FRX 記錄。回 {kind, offset, record_bytes,
    payload_bytes, payload|value|items}；格式不符 raise ValueError。
    kind: vb23-picture/vb6-picture-lt/vb6-stdpicture/vb6-text/
    caption-string/list/itemdata。"""
    if offset < 0 or offset >= len(data):
        raise ValueError("FRX offset out of range: %d" % offset)
    d = data[offset:]

    def need(n):
        if len(d) < n:
            raise ValueError("FRX record truncated at %d" % offset)

    if kind == "vb23-picture":
        need(4)
        ln = struct.unpack_from("<I", d, 0)[0]
        need(4 + ln)
        return {"kind": kind, "offset": offset,
                "record_bytes": 4 + ln, "payload_bytes": ln,
                "payload": bytes(d[4:4 + ln])}
    if kind == "vb6-picture-lt":
        need(12)
        total, sig, ln = struct.unpack_from("<III", d, 0)
        if sig != 0x746C:
            raise ValueError("FRX lt signature mismatch at %d" % offset)
        if total != ln + 8:
            raise ValueError("FRX lt length mismatch at %d" % offset)
        need(12 + ln)
        return {"kind": kind, "offset": offset,
                "record_bytes": 12 + ln, "payload_bytes": ln,
                "payload": bytes(d[12:12 + ln])}
    if kind == "vb6-stdpicture":
        need(20)
        total = struct.unpack_from("<I", d, 0)[0]
        if d[4:20] != _EXP_STDPICTURE_CLSID:
            raise ValueError("FRX StdPicture CLSID mismatch at %d"
                             % offset)
        if total < 16:
            raise ValueError("FRX StdPicture length mismatch at %d"
                             % offset)
        ln = total - 16
        need(4 + total)
        return {"kind": kind, "offset": offset,
                "record_bytes": 4 + total, "payload_bytes": ln,
                "payload": bytes(d[20:20 + ln])}
    if kind == "vb6-text":
        need(1)
        if d[0] == 0xFF:
            need(3)
            ln = struct.unpack_from("<H", d, 1)[0]
            hdr = 3
        else:
            ln = d[0]
            hdr = 1
        need(hdr + ln)
        return {"kind": kind, "offset": offset,
                "record_bytes": hdr + ln, "payload_bytes": ln,
                "value": bytes(d[hdr:hdr + ln])}
    if kind == "caption-string":
        need(4)
        ln = struct.unpack_from("<I", d, 0)[0]
        need(4 + ln)
        return {"kind": kind, "offset": offset,
                "record_bytes": 4 + ln, "payload_bytes": ln,
                "value": bytes(d[4:4 + ln])}
    if kind == "list":
        need(4)
        count, longest = struct.unpack_from("<HH", d, 0)
        pos = 4
        items = []
        for _ in range(count):
            need(pos + 2)
            ln = struct.unpack_from("<H", d, pos)[0]
            pos += 2
            need(pos + ln)
            items.append(bytes(d[pos:pos + ln]))
            pos += ln
        if items and max(len(i) for i in items) != longest:
            raise ValueError("FRX list longest mismatch at %d" % offset)
        return {"kind": kind, "offset": offset, "record_bytes": pos,
                "payload_bytes": pos - 4, "items": items}
    if kind == "itemdata":
        need(2)
        count = struct.unpack_from("<H", d, 0)[0]
        need(2 + 4 * count)
        vals = [struct.unpack_from("<i", d, 2 + 4 * i)[0]
                for i in range(count)]
        return {"kind": kind, "offset": offset,
                "record_bytes": 2 + 4 * count,
                "payload_bytes": 4 * count, "items": vals}
    raise ValueError("unknown FRX record kind: %r" % (kind,))


class _ExpFrx:
    """FRX 容器：依目標版本序列化記錄，參照格式隨版本
    （VB6 加引號、VB2/VB3 不加引號，offset 為 hex）。"""

    def __init__(self, filename, target_vb6=False):
        self.filename = filename
        self.target_vb6 = target_vb6
        self.data = bytearray()
        self.entries = []

    def _ref(self, off):
        if self.target_vb6:
            return '"%s":%04X' % (self.filename, off)
        return "%s:%04X" % (self.filename, off)

    def _add_record(self, record, kind, cls, prop_name, fmt,
                    payload_bytes):
        off = len(self.data)
        self.data += record
        self.entries.append({"offset": off, "bytes": payload_bytes,
                             "record_bytes": len(record),
                             "record_kind": kind, "class": cls,
                             "property": prop_name, "format": fmt})
        return self._ref(off)

    def add(self, payload, cls, prop_name, fmt, custom=False):
        record, kind = _exp_frx_record_picture(
            payload, self.target_vb6, custom)
        return self._add_record(record, kind, cls, prop_name, fmt,
                                len(payload))

    def add_string(self, data, cls, prop_name, kind):
        record, rkind = _exp_frx_record_string(data, kind)
        return self._add_record(record, rkind, cls, prop_name,
                                "string", len(data))

    def add_list(self, items, cls, prop_name):
        record, kind = _exp_frx_record_list(items)
        return self._add_record(record, kind, cls, prop_name,
                                "list", sum(len(i) for i in items))

    def add_itemdata(self, values, cls, prop_name):
        record, kind = _exp_frx_record_itemdata(values)
        return self._add_record(record, kind, cls, prop_name,
                                "itemdata", 4 * len(values))
