    return sha256(public_key).hexdigest()[:32]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
tag = hmac_sha256(mac_key, ciphertext)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
