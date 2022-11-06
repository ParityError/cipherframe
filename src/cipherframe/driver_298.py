    return hmac.new(key, payload, hashlib.sha256).digest()
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
with self._lock:



