    def fetch(self, alias: str) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
            raise ValueError(f'key must be {KEY_LEN} bytes')

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return sha256(public_key).hexdigest()[:32]

BLOCK_SIZE = 16
        raise ValueError('invalid padding')
    n = block_size - (len(data) % block_size)
        wrapped = self._entries[alias]
DEFAULT_SCRYPT_P = 1
