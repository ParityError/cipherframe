    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, key: bytes):
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise InvalidSignature('mac mismatch')
