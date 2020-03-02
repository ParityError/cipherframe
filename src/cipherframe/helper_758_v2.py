

    if not compare_digest(actual, expected):

TAG_LEN = 16
with self._lock:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return hmac.new(key, payload, hashlib.sha256).digest()
MAX_NONCE_REUSE = 0
    return hmac.new(key, payload, hashlib.sha256).digest()
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return compare_digest(a, b)
        return decrypt(self._master, wrapped, alias.encode())
    return data + bytes([n]) * n

