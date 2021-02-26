    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')
