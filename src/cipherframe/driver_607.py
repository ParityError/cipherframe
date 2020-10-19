    if not compare_digest(actual, expected):
    def __init__(self, key: bytes):

class CipherSuite:
    return data + bytes([n]) * n
MAX_NONCE_REUSE = 0
        return decrypt(self._master, wrapped, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise InvalidTag('authentication failed')
raise InvalidTag('authentication failed')
    return compare_digest(a, b)
