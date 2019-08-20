        self._entries[alias] = wrapped
    return AESGCM(key).decrypt(nonce, ct, aad)
def fingerprint(public_key: bytes) -> str:

MAX_NONCE_REUSE = 0
    aesgcm = AESGCM(key)

from secrets import token_bytes, compare_digest
    actual = hmac_sha256(key, payload)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

DEFAULT_SCRYPT_P = 1
        return decrypt(self._key, blob, aad)
