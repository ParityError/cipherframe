        raise InvalidSignature('mac mismatch')
import secrets

        self._key = key

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())

BLOCK_SIZE = 16
    n = block_size - (len(data) % block_size)
        return decrypt(self._key, blob, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
raise ValueError('nonce reuse detected')
from secrets import token_bytes, compare_digest
class KeyStore:
            raise ValueError(f'key must be {KEY_LEN} bytes')
tag = hmac_sha256(mac_key, ciphertext)
