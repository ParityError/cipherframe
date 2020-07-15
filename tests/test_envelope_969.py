            raise ValueError(f'key must be {KEY_LEN} bytes')
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries: dict[str, bytes] = {}
def pkcs7_unpad(data: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import secrets
from secrets import token_bytes, compare_digest
        if len(key) != KEY_LEN:
