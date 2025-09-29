# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import KaitaiStruct, KaitaiStream, BytesIO
from enum import IntEnum


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class KrecPj64k(KaitaiStruct):
    def __init__(self, _io, _parent=None, _root=None):
        super(KrecPj64k, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self
        self._read()

    def _read(self):
        self.header = KrecPj64k.Header(self._io, self, self._root)
        self.playback = []
        i = 0
        while not self._io.is_eof():
            self.playback.append(KrecPj64k.Playback(self._io, self, self._root))
            i += 1



    def _fetch_instances(self):
        pass
        self.header._fetch_instances()
        for i in range(len(self.playback)):
            pass
            self.playback[i]._fetch_instances()


    class ApplyCheat(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(KrecPj64k.ApplyCheat, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.unknown1 = self._io.read_u2le()
            self.cheat_id = self._io.read_u4le()
            self.code_id = self._io.read_u4le()
            self.command = self._io.read_u4le()
            self.value = self._io.read_u4le()
            self.unknown2 = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class EventChat(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(KrecPj64k.EventChat, self).__init__(_io)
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
            super(KrecPj64k.EventDrop, self).__init__(_io)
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
            super(KrecPj64k.EventValues, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.size = self._io.read_s2le()
            self._raw_values = self._io.read_bytes(self.size)
            _io__raw_values = KaitaiStream(BytesIO(self._raw_values))
            self.values = KrecPj64k.Values(self._root.header.player_count, self.size, _io__raw_values, self, self._root)


        def _fetch_instances(self):
            pass
            self.values._fetch_instances()


    class GetKeys(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(KrecPj64k.GetKeys, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.unknown1 = self._io.read_s2le()
            self.raw_data = self._io.read_u4le()
            self.plugin = self._io.read_u4le()
            self.os_cont_pad = KrecPj64k.OsContPad(self._io, self, self._root)
            self.unknown2 = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass
            self.os_cont_pad._fetch_instances()


    class Header(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(KrecPj64k.Header, self).__init__(_io)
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


    class OsContPad(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(KrecPj64k.OsContPad, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.button = self._io.read_u2be()
            self.stick_x = self._io.read_s1()
            self.stick_y = self._io.read_s1()


        def _fetch_instances(self):
            pass

        @property
        def a_button(self):
            if hasattr(self, '_m_a_button'):
                return self._m_a_button

            self._m_a_button = self.button >> 8 & 128 > 0
            return getattr(self, '_m_a_button', None)

        @property
        def b_button(self):
            if hasattr(self, '_m_b_button'):
                return self._m_b_button

            self._m_b_button = self.button >> 8 & 64 > 0
            return getattr(self, '_m_b_button', None)

        @property
        def d_cbutton(self):
            if hasattr(self, '_m_d_cbutton'):
                return self._m_d_cbutton

            self._m_d_cbutton = self.button & 4 > 0
            return getattr(self, '_m_d_cbutton', None)

        @property
        def d_dpad(self):
            if hasattr(self, '_m_d_dpad'):
                return self._m_d_dpad

            self._m_d_dpad = self.button >> 8 & 4 > 0
            return getattr(self, '_m_d_dpad', None)

        @property
        def l_cbutton(self):
            if hasattr(self, '_m_l_cbutton'):
                return self._m_l_cbutton

            self._m_l_cbutton = self.button & 2 > 0
            return getattr(self, '_m_l_cbutton', None)

        @property
        def l_dpad(self):
            if hasattr(self, '_m_l_dpad'):
                return self._m_l_dpad

            self._m_l_dpad = self.button >> 8 & 2 > 0
            return getattr(self, '_m_l_dpad', None)

        @property
        def l_trig(self):
            if hasattr(self, '_m_l_trig'):
                return self._m_l_trig

            self._m_l_trig = self.button & 32 > 0
            return getattr(self, '_m_l_trig', None)

        @property
        def r_cbutton(self):
            if hasattr(self, '_m_r_cbutton'):
                return self._m_r_cbutton

            self._m_r_cbutton = self.button & 1 > 0
            return getattr(self, '_m_r_cbutton', None)

        @property
        def r_dpad(self):
            if hasattr(self, '_m_r_dpad'):
                return self._m_r_dpad

            self._m_r_dpad = self.button >> 8 & 1 > 0
            return getattr(self, '_m_r_dpad', None)

        @property
        def r_trig(self):
            if hasattr(self, '_m_r_trig'):
                return self._m_r_trig

            self._m_r_trig = self.button & 16 > 0
            return getattr(self, '_m_r_trig', None)

        @property
        def reserved1(self):
            if hasattr(self, '_m_reserved1'):
                return self._m_reserved1

            self._m_reserved1 = self.button & 64 > 0
            return getattr(self, '_m_reserved1', None)

        @property
        def reserved2(self):
            if hasattr(self, '_m_reserved2'):
                return self._m_reserved2

            self._m_reserved2 = self.button & 128 > 0
            return getattr(self, '_m_reserved2', None)

        @property
        def start_button(self):
            if hasattr(self, '_m_start_button'):
                return self._m_start_button

            self._m_start_button = self.button >> 8 & 16 > 0
            return getattr(self, '_m_start_button', None)

        @property
        def u_cbutton(self):
            if hasattr(self, '_m_u_cbutton'):
                return self._m_u_cbutton

            self._m_u_cbutton = self.button & 8 > 0
            return getattr(self, '_m_u_cbutton', None)

        @property
        def u_dpad(self):
            if hasattr(self, '_m_u_dpad'):
                return self._m_u_dpad

            self._m_u_dpad = self.button >> 8 & 8 > 0
            return getattr(self, '_m_u_dpad', None)

        @property
        def z_trig(self):
            if hasattr(self, '_m_z_trig'):
                return self._m_z_trig

            self._m_z_trig = self.button >> 8 & 32 > 0
            return getattr(self, '_m_z_trig', None)


    class PifReserved(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(KrecPj64k.PifReserved, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.data = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass


    class Playback(KaitaiStruct):

        class Event(IntEnum):
            chat = 8
            values = 18
            drop = 20
        def __init__(self, _io, _parent=None, _root=None):
            super(KrecPj64k.Playback, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.type = KaitaiStream.resolve_enum(KrecPj64k.Playback.Event, self._io.read_s1())
            _on = self.type
            if _on == KrecPj64k.Playback.Event.chat:
                pass
                self.data = KrecPj64k.EventChat(self._io, self, self._root)
            elif _on == KrecPj64k.Playback.Event.drop:
                pass
                self.data = KrecPj64k.EventDrop(self._io, self, self._root)
            elif _on == KrecPj64k.Playback.Event.values:
                pass
                self.data = KrecPj64k.EventValues(self._io, self, self._root)


        def _fetch_instances(self):
            pass
            _on = self.type
            if _on == KrecPj64k.Playback.Event.chat:
                pass
                self.data._fetch_instances()
            elif _on == KrecPj64k.Playback.Event.drop:
                pass
                self.data._fetch_instances()
            elif _on == KrecPj64k.Playback.Event.values:
                pass
                self.data._fetch_instances()


    class Port(KaitaiStruct):

        class Type(IntEnum):
            get_keys = 32
            read_controller = 33
            apply_cheat = 36
        def __init__(self, _io, _parent=None, _root=None):
            super(KrecPj64k.Port, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.id = self._io.read_s1()
            self.type = KaitaiStream.resolve_enum(KrecPj64k.Port.Type, self._io.read_s1())
            _on = self.type
            if _on == KrecPj64k.Port.Type.apply_cheat:
                pass
                self.data = KrecPj64k.ApplyCheat(self._io, self, self._root)
            elif _on == KrecPj64k.Port.Type.get_keys:
                pass
                self.data = KrecPj64k.GetKeys(self._io, self, self._root)
            elif _on == KrecPj64k.Port.Type.read_controller:
                pass
                self.data = KrecPj64k.ReadController(self._io, self, self._root)


        def _fetch_instances(self):
            pass
            _on = self.type
            if _on == KrecPj64k.Port.Type.apply_cheat:
                pass
                self.data._fetch_instances()
            elif _on == KrecPj64k.Port.Type.get_keys:
                pass
                self.data._fetch_instances()
            elif _on == KrecPj64k.Port.Type.read_controller:
                pass
                self.data._fetch_instances()

        @property
        def player_id(self):
            if hasattr(self, '_m_player_id'):
                return self._m_player_id

            self._m_player_id = self.id - 15
            return getattr(self, '_m_player_id', None)


    class ReadController(KaitaiStruct):

        class PifCmd(IntEnum):
            get_status = 0
            read_values = 1
            read_pak = 2
            write_pak = 3
            read_eeprom = 4
            write_eeprom = 5
            reset_controller = 255
        def __init__(self, _io, _parent=None, _root=None):
            super(KrecPj64k.ReadController, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.unknown1 = self._io.read_s2le()
            self.pif_tx_len = self._io.read_u1()
            self.pif_rx_len = self._io.read_u1()
            self.pif_tx = KaitaiStream.resolve_enum(KrecPj64k.ReadController.PifCmd, self._io.read_u1())
            _on = self.pif_tx
            if _on == KrecPj64k.ReadController.PifCmd.read_values:
                pass
                self._raw_pif_rx = self._io.read_bytes(self.pif_rx_len)
                _io__raw_pif_rx = KaitaiStream(BytesIO(self._raw_pif_rx))
                self.pif_rx = KrecPj64k.OsContPad(_io__raw_pif_rx, self, self._root)
            else:
                pass
                self._raw_pif_rx = self._io.read_bytes(self.pif_rx_len)
                _io__raw_pif_rx = KaitaiStream(BytesIO(self._raw_pif_rx))
                self.pif_rx = KrecPj64k.PifReserved(_io__raw_pif_rx, self, self._root)
            self.unknown2 = self._io.read_bytes_full()


        def _fetch_instances(self):
            pass
            _on = self.pif_tx
            if _on == KrecPj64k.ReadController.PifCmd.read_values:
                pass
                self.pif_rx._fetch_instances()
            else:
                pass
                self.pif_rx._fetch_instances()

        @property
        def os_cont_pad(self):
            if hasattr(self, '_m_os_cont_pad'):
                return self._m_os_cont_pad

            if self.pif_tx == KrecPj64k.ReadController.PifCmd.read_values:
                pass
                self._m_os_cont_pad = self.pif_rx

            return getattr(self, '_m_os_cont_pad', None)


    class Values(KaitaiStruct):
        def __init__(self, count, size, _io, _parent=None, _root=None):
            super(KrecPj64k.Values, self).__init__(_io)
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
                self.ports.append(KrecPj64k.Port(_io__raw_ports, self, self._root))
                i += 1



        def _fetch_instances(self):
            pass
            for i in range(len(self.ports)):
                pass
                self.ports[i]._fetch_instances()




