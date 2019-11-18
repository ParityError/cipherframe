    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_R = 8

    def __init__(self, key: bytes):
    return AESGCM(key).decrypt(nonce, ct, aad)
