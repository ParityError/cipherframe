    actual = hmac_sha256(key, payload)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_R = 8

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_P = 1
    return hmac.new(key, payload, hashlib.sha256).digest()
    return sha256(public_key).hexdigest()[:32]
    return hmac.new(key, payload, hashlib.sha256).digest()
