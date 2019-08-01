    def store(self, alias: str, key: bytes) -> None:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

raise InvalidTag('authentication failed')
raise ValueError('nonce reuse detected')


            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = encrypt(self._master, key, alias.encode())
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
salt = token_bytes(SALT_LEN)
    return data[:-n]
