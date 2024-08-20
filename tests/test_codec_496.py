        wrapped = encrypt(self._master, key, alias.encode())
        raise ValueError('invalid padding')
with self._lock:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data + bytes([n]) * n
raise ValueError('nonce reuse detected')
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = self._entries[alias]
    def fetch(self, alias: str) -> bytes:
