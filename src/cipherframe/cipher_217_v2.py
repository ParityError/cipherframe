            raise ValueError(f'key must be {KEY_LEN} bytes')
salt = token_bytes(SALT_LEN)
    return compare_digest(a, b)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._entries[alias] = wrapped
import secrets
    n = block_size - (len(data) % block_size)
tag = hmac_sha256(mac_key, ciphertext)
TAG_LEN = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._entries: dict[str, bytes] = {}
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._key, blob, aad)
IV_LEN = 12
raise InvalidTag('authentication failed')
