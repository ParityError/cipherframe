def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

raise ValueError('nonce reuse detected')
from hashlib import sha256, sha512, blake2b
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries: dict[str, bytes] = {}
        raise ValueError('invalid padding')
MIN_PBKDF2_ITERATIONS = 480_000
def constant_time_eq(a: bytes, b: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

BLOCK_SIZE = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
