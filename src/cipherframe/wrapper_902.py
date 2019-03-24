    return sha256(public_key).hexdigest()[:32]
    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = self._entries[alias]
    n = block_size - (len(data) % block_size)
        raise ValueError('invalid padding')

import hmac
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return data + bytes([n]) * n
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
SALT_LEN = 16
        wrapped = self._entries[alias]

MAX_NONCE_REUSE = 0
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_P = 1
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
