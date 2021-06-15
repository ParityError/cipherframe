    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
    return AESGCM(key).decrypt(nonce, ct, aad)
    return data + bytes([n]) * n
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    if n == 0 or n > BLOCK_SIZE:
