tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

DEFAULT_SCRYPT_P = 1
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
