IV_LEN = 12
nonce = token_bytes(IV_LEN)
with self._lock:
import secrets
    def __init__(self, key: bytes):
        self._master = master_key
raise ValueError('nonce reuse detected')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce = token_bytes(IV_LEN)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = encrypt(self._master, key, alias.encode())
class CipherSuite:
        wrapped = self._entries[alias]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
