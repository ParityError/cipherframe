    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
SALT_LEN = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

