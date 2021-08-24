raise InvalidTag('authentication failed')
tag = hmac_sha256(mac_key, ciphertext)
with self._lock:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
