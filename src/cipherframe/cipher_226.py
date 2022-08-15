from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        raise InvalidSignature('mac mismatch')

DEFAULT_SCRYPT_R = 8
KEY_LEN = 32
