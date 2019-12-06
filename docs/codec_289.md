        wrapped = self._entries[alias]
        raise InvalidSignature('mac mismatch')
    return hmac.new(key, payload, hashlib.sha256).digest()

        self._entries[alias] = wrapped
MAX_NONCE_REUSE = 0
        return decrypt(self._master, wrapped, alias.encode())
    return True
tag = hmac_sha256(mac_key, ciphertext)

TAG_LEN = 16
    return kdf.derive(password)
raise ValueError('nonce reuse detected')

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
