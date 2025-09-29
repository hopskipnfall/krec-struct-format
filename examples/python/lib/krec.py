# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import KaitaiStruct, KaitaiStream, BytesIO
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class Krec(KaitaiStruct):
    def __init__(self, _io, _parent=None, _root=None):
        super(Krec, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self
        self._read()

    def _read(self):
        self.header = Krec.Header(self._io, self, self._root)
        self.playback = []
        i = 0
        while not self._io.is_eof():
            self.playback.append(Krec.Playback(self._io, self, self._root))
            i += 1



    def _fetch_instances(self):
        pass
        self.header._fetch_instances()
        for i in range(len(self.playback)):
            pass
            self.playback[i]._fetch_instances()


    class EventChat(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(Krec.EventChat, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.nickname = (self._io.read_bytes_term(0, False, True, True)).decode(u"UTF-8")
            self.message = (self._io.read_bytes_term(0, False, True, True)).decode(u"UTF-8")


        def _fetch_instances(self):
            pass


    class EventDrop(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(Krec.EventDrop, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.nickname = (self._io.read_bytes_term(0, False, True, True)).decode(u"UTF-8")
            self.player_id = self._io.read_s4le()


        def _fetch_instances(self):
            pass


    class EventValues(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(Krec.EventValues, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.size = self._io.read_s2le()
            self._raw_values = self._io.read_bytes(self.size)
            _io__raw_values = KaitaiStream(BytesIO(self._raw_values))
            self.values = Krec.Values(self._root.header.player_count, self.size, _io__raw_values, self, self._root)


        def _fetch_instances(self):
            pass
            self.values._fetch_instances()


    class Header(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(Krec.Header, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.magic = self._io.read_bytes(4)
            if not self.magic == b"\x4B\x52\x43\x30":
                raise kaitaistruct.ValidationNotEqualError(b"\x4B\x52\x43\x30", self.magic, self._io, u"/types/header/seq/0")
            self.app_name = (KaitaiStream.bytes_terminate(self._io.read_bytes(128), 0, False)).decode(u"UTF-8")
            self.game_name = (KaitaiStream.bytes_terminate(self._io.read_bytes(128), 0, False)).decode(u"UTF-8")
            self.time = self._io.read_s4le()
            self.player_id = self._io.read_s4le()
            self.player_count = self._io.read_s4le()


        def _fetch_instances(self):
            pass


    class Playback(KaitaiStruct):

        class Event(IntEnum):
            chat = 8
            values = 18
            drop = 20
        def __init__(self, _io, _parent=None, _root=None):
            super(Krec.Playback, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.type = KaitaiStream.resolve_enum(Krec.Playback.Event, self._io.read_s1())
            _on = self.type
            if _on == Krec.Playback.Event.chat:
                pass
                self.data = Krec.EventChat(self._io, self, self._root)
            elif _on == Krec.Playback.Event.drop:
                pass
                self.data = Krec.EventDrop(self._io, self, self._root)
            elif _on == Krec.Playback.Event.values:
                pass
                self.data = Krec.EventValues(self._io, self, self._root)


        def _fetch_instances(self):
            pass
            _on = self.type
            if _on == Krec.Playback.Event.chat:
                pass
                self.data._fetch_instances()
            elif _on == Krec.Playback.Event.drop:
                pass
                self.data._fetch_instances()
            elif _on == Krec.Playback.Event.values:
                pass
                self.data._fetch_instances()


    class Port(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(Krec.Port, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.id = self._io.read_s1()
            self.type = self._io.read_s1()
            self.data = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class Values(KaitaiStruct):
        def __init__(self, count, size, _io, _parent=None, _root=None):
            super(Krec.Values, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self.count = count
            self.size = size
            self._read()

        def _read(self):
            self._raw_ports = []
            self.ports = []
            i = 0
            while not self._io.is_eof():
                self._raw_ports.append(self._io.read_bytes(self.size // self.count))
                _io__raw_ports = KaitaiStream(BytesIO(self._raw_ports[-1]))
                self.ports.append(Krec.Port(_io__raw_ports, self, self._root))
                i += 1



        def _fetch_instances(self):
            pass
            for i in range(len(self.ports)):
                pass
                self.ports[i]._fetch_instances()




