from cryptography.hazmat.primitives import hashes, padding

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    return compare_digest(a, b)
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
    nonce = token_bytes(IV_LEN)
