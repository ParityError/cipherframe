            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.backends import default_backend
        wrapped = encrypt(self._master, key, alias.encode())
    def store(self, alias: str, key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise InvalidSignature('mac mismatch')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
