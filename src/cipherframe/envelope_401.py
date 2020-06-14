    def __init__(self, master_key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._master, wrapped, alias.encode())
import hmac
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = data[-1]

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return decrypt(self._key, blob, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


