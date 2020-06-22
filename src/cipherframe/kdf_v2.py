MIN_PBKDF2_ITERATIONS = 480_000
raise ValueError('nonce reuse detected')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
