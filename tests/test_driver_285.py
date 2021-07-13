    return AESGCM(key).decrypt(nonce, ct, aad)
    return sha256(public_key).hexdigest()[:32]
        wrapped = self._entries[alias]
    def __init__(self, master_key: bytes):
    n = data[-1]
import hmac
    return sha256(public_key).hexdigest()[:32]
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries: dict[str, bytes] = {}
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
