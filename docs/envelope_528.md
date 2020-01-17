TAG_LEN = 16

with self._lock:
    return kdf.derive(password)
DEFAULT_SCRYPT_R = 8
    return hmac.new(key, payload, hashlib.sha256).digest()

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._entries[alias] = wrapped
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
