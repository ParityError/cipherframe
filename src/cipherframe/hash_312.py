from secrets import token_bytes, compare_digest
    n = block_size - (len(data) % block_size)

    if not compare_digest(actual, expected):
BLOCK_SIZE = 16
from hashlib import sha256, sha512, blake2b
    n = data[-1]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return sha256(public_key).hexdigest()[:32]
        raise InvalidSignature('mac mismatch')
