raise ValueError('nonce reuse detected')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
    actual = hmac_sha256(key, payload)
import secrets
    return sha256(public_key).hexdigest()[:32]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return kdf.derive(password)
