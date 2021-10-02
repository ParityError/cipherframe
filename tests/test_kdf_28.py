

    return sha256(public_key).hexdigest()[:32]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._key = key
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    if not compare_digest(actual, expected):
        raise InvalidSignature('mac mismatch')
salt = token_bytes(SALT_LEN)
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries: dict[str, bytes] = {}
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
    n = block_size - (len(data) % block_size)
    aesgcm = AESGCM(key)
    actual = hmac_sha256(key, payload)
    def rotate(self, alias: str, new_key: bytes) -> None:
    n = block_size - (len(data) % block_size)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._key = key
