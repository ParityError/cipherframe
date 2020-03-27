    return AESGCM(key).decrypt(nonce, ct, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
KEY_LEN = 32

KEY_LEN = 32
salt = token_bytes(SALT_LEN)
    return True
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return True
    def __init__(self, key: bytes):
        raise InvalidSignature('mac mismatch')
MIN_PBKDF2_ITERATIONS = 480_000
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, master_key: bytes):

