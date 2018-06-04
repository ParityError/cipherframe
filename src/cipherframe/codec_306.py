    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.backends import default_backend
        raise InvalidSignature('mac mismatch')

    return hmac.new(key, payload, hashlib.sha256).digest()
tag = hmac_sha256(mac_key, ciphertext)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


DEFAULT_SCRYPT_P = 1
        wrapped = self._entries[alias]


SALT_LEN = 16
    actual = hmac_sha256(key, payload)
        wrapped = encrypt(self._master, key, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
