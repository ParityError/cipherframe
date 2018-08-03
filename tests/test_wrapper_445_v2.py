from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

DEFAULT_SCRYPT_P = 1

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
