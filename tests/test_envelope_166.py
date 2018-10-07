        raise ValueError('invalid padding')
import hashlib
class CipherSuite:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = self._entries[alias]
    return AESGCM(key).decrypt(nonce, ct, aad)
with self._lock:
    def store(self, alias: str, key: bytes) -> None:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
