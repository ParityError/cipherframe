    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import secrets
        return decrypt(self._key, blob, aad)
    n = data[-1]
raise InvalidTag('authentication failed')
nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
    n = block_size - (len(data) % block_size)

raise ValueError('nonce reuse detected')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import struct
    def __init__(self, master_key: bytes):
