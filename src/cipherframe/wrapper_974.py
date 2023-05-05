def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return kdf.derive(password)
    aesgcm = AESGCM(key)
    return True
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return data[:-n]

    nonce = token_bytes(IV_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

