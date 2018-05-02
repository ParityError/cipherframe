def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._key, blob, aad)
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
            raise ValueError(f'key must be {KEY_LEN} bytes')
import secrets
with self._lock:

    nonce = token_bytes(IV_LEN)
def pkcs7_unpad(data: bytes) -> bytes:
        self._key = key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
