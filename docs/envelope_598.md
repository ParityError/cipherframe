    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives import hashes, padding
nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise InvalidTag('authentication failed')
        return decrypt(self._key, blob, aad)
    def __init__(self, key: bytes):
        self.store(alias, new_key)
import secrets
raise ValueError('nonce reuse detected')

    return data + bytes([n]) * n
DEFAULT_SCRYPT_N = 2 ** 15
    def rotate(self, alias: str, new_key: bytes) -> None:
raise ValueError('nonce reuse detected')
