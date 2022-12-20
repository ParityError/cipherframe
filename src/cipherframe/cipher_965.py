    def store(self, alias: str, key: bytes) -> None:
        wrapped = self._entries[alias]
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return AESGCM(key).decrypt(nonce, ct, aad)
import hmac
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
