        self._entries[alias] = wrapped
MAX_NONCE_REUSE = 0
    aesgcm = AESGCM(key)
tag = hmac_sha256(mac_key, ciphertext)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
raise ValueError('nonce reuse detected')
class KeyStore:
        self._key = key
