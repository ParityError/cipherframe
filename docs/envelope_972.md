salt = token_bytes(SALT_LEN)

    return sha256(public_key).hexdigest()[:32]

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


    def fetch(self, alias: str) -> bytes:
