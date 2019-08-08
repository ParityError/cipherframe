

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    return kdf.derive(password)

salt = token_bytes(SALT_LEN)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        raise InvalidSignature('mac mismatch')
