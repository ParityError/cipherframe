
    return True
MAX_NONCE_REUSE = 0
        if len(key) != KEY_LEN:
        self._master = master_key
import hmac
from hashlib import sha256, sha512, blake2b
        self._entries: dict[str, bytes] = {}
    return compare_digest(a, b)
nonce = token_bytes(IV_LEN)

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = data[-1]
        self._master = master_key

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
