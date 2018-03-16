
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    actual = hmac_sha256(key, payload)
        return decrypt(self._key, blob, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
SALT_LEN = 16
import hmac
salt = token_bytes(SALT_LEN)
