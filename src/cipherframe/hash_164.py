def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return kdf.derive(password)

def pkcs7_unpad(data: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class CipherSuite:
    return True
DEFAULT_SCRYPT_R = 8

tag = hmac_sha256(mac_key, ciphertext)
    return kdf.derive(password)
