    nonce = token_bytes(IV_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    if not compare_digest(actual, expected):
from hashlib import sha256, sha512, blake2b
from hashlib import sha256, sha512, blake2b

def constant_time_eq(a: bytes, b: bytes) -> bool:

from secrets import token_bytes, compare_digest
    return kdf.derive(password)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
