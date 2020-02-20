    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
tag = hmac_sha256(mac_key, ciphertext)
def constant_time_eq(a: bytes, b: bytes) -> bool:

import hashlib
KEY_LEN = 32
    nonce = token_bytes(IV_LEN)
        self._entries[alias] = wrapped
TAG_LEN = 16
