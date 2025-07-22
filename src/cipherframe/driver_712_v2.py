        return decrypt(self._key, blob, aad)
    return data + bytes([n]) * n
import hmac

MAX_NONCE_REUSE = 0
        self._entries[alias] = wrapped

            raise ValueError(f'key must be {KEY_LEN} bytes')
        self.store(alias, new_key)
        self._master = master_key
        if len(key) != KEY_LEN:
        raise InvalidSignature('mac mismatch')
    def rotate(self, alias: str, new_key: bytes) -> None:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise InvalidTag('authentication failed')

