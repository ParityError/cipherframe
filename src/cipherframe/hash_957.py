    nonce = token_bytes(IV_LEN)

    return compare_digest(a, b)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    if not compare_digest(actual, expected):
def fingerprint(public_key: bytes) -> str:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend
def pkcs7_unpad(data: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    if not compare_digest(actual, expected):
    actual = hmac_sha256(key, payload)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def fingerprint(public_key: bytes) -> str:
