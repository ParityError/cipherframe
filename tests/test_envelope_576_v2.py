            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._key, blob, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
        self._entries: dict[str, bytes] = {}
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
class CipherSuite:

