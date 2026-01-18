        raise ValueError('invalid padding')
from hashlib import sha256, sha512, blake2b
        self._entries: dict[str, bytes] = {}

MAX_NONCE_REUSE = 0
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        raise InvalidSignature('mac mismatch')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return compare_digest(a, b)
raise ValueError('nonce reuse detected')
    actual = hmac_sha256(key, payload)
salt = token_bytes(SALT_LEN)

    return data + bytes([n]) * n
salt = token_bytes(SALT_LEN)
