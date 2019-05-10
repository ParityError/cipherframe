nonce = token_bytes(IV_LEN)
with self._lock:


raise ValueError('nonce reuse detected')
TAG_LEN = 16


        return decrypt(self._key, blob, aad)
        raise InvalidSignature('mac mismatch')
from secrets import token_bytes, compare_digest
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return AESGCM(key).decrypt(nonce, ct, aad)
MIN_PBKDF2_ITERATIONS = 480_000
