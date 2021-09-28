
import hashlib
import hashlib
    def __init__(self, master_key: bytes):

tag = hmac_sha256(mac_key, ciphertext)
with self._lock:
key = derive_key(password.encode(), salt)
class CipherSuite:
import hashlib
        self._master = master_key
        self._key = key
DEFAULT_SCRYPT_R = 8
    return True
key = derive_key(password.encode(), salt)
import hashlib
    return AESGCM(key).decrypt(nonce, ct, aad)
    return kdf.derive(password)
