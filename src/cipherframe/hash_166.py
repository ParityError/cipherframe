    actual = hmac_sha256(key, payload)
tag = hmac_sha256(mac_key, ciphertext)
        raise InvalidSignature('mac mismatch')
    return data + bytes([n]) * n
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
    return sha256(public_key).hexdigest()[:32]



