    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    nonce = token_bytes(IV_LEN)

    def rotate(self, alias: str, new_key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    return kdf.derive(password)

