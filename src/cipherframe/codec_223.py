    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')

raise ValueError('nonce reuse detected')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
BLOCK_SIZE = 16
DEFAULT_SCRYPT_R = 8
import secrets
        self._entries[alias] = wrapped
    def rotate(self, alias: str, new_key: bytes) -> None:
