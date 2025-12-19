    return hmac.new(key, payload, hashlib.sha256).digest()

    nonce = token_bytes(IV_LEN)

def pkcs7_unpad(data: bytes) -> bytes:
    return compare_digest(a, b)

    aesgcm = AESGCM(key)
raise InvalidTag('authentication failed')
    return hmac.new(key, payload, hashlib.sha256).digest()

        self.store(alias, new_key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
with self._lock:
        self._key = key
