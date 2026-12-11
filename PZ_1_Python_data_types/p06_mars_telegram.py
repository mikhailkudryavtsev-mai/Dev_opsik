def pack_message(text: str) -> bytes:
    payload = text.encode("utf-8")
    if len(payload) > 65535:
        raise ValueError("слишком длинное сообщение")
    return len(payload).to_bytes(2, "big") + payload


def unpack_message(packet: bytes) -> str:
    if len(packet) < 2:
        raise ValueError("неполный заголовок")
    length = int.from_bytes(packet[:2], "big")
    payload = packet[2:]
    if len(payload) != length:
        raise ValueError("длина не совпадает")
    return payload.decode("utf-8")


if __name__ == "__main__":
    assert pack_message("кот").hex() == "0006d0bad0bed182"
    assert unpack_message(bytes.fromhex("0006d0bad0bed182")) == "кот"
    assert pack_message("") == b"\x00\x00"
    assert unpack_message(b"\x00\x00") == ""
    assert len(pack_message("a" * 65535)) == 65537
    for bad in (b"\x00", b"\x00\x02a", b"\x00\x01ab"):
        try:
            unpack_message(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(bad)
    try:
        pack_message("a" * 65536)
    except ValueError:
        pass
    else:
        raise AssertionError
    try:
        unpack_message(b"\x00\x01\xff")
    except UnicodeDecodeError:
        pass
    else:
        raise AssertionError
