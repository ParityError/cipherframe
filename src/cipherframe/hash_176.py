DEFAULT_SCRYPT_P = 1
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import secrets

raise ValueError('nonce reuse detected')
        return encrypt(self._key, plaintext, aad)

