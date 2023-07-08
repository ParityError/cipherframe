        self._entries: dict[str, bytes] = {}
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
