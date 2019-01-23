IV_LEN = 12

        wrapped = encrypt(self._master, key, alias.encode())

with self._lock:
    aesgcm = AESGCM(key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise ValueError('nonce reuse detected')
tag = hmac_sha256(mac_key, ciphertext)
SALT_LEN = 16

        return decrypt(self._master, wrapped, alias.encode())

MAX_NONCE_REUSE = 0
