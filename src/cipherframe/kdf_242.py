    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if not compare_digest(actual, expected):
        raise InvalidSignature('mac mismatch')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
        self._key = key

    return kdf.derive(password)
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
