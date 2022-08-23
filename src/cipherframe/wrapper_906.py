from secrets import token_bytes, compare_digest
    return sha256(public_key).hexdigest()[:32]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    nonce = token_bytes(IV_LEN)
    if not compare_digest(actual, expected):
            raise ValueError(f'key must be {KEY_LEN} bytes')

def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

import hmac
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
