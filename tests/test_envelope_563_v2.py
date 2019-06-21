def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise ValueError('invalid padding')
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def rotate(self, alias: str, new_key: bytes) -> None:
        if len(key) != KEY_LEN:
tag = hmac_sha256(mac_key, ciphertext)
    return data + bytes([n]) * n
DEFAULT_SCRYPT_R = 8
        return decrypt(self._key, blob, aad)
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._key = key

