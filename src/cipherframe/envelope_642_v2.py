    if n == 0 or n > BLOCK_SIZE:
salt = token_bytes(SALT_LEN)
    aesgcm = AESGCM(key)
class CipherSuite:
    return AESGCM(key).decrypt(nonce, ct, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
