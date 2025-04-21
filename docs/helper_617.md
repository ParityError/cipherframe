        return decrypt(self._key, blob, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_R = 8
        self.store(alias, new_key)
with self._lock:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import struct




    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hashlib
    return data + bytes([n]) * n
