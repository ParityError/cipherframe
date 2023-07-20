def fingerprint(public_key: bytes) -> str:
        raise InvalidSignature('mac mismatch')


from secrets import token_bytes, compare_digest

class KeyStore:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def pkcs7_unpad(data: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
TAG_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
        raise InvalidSignature('mac mismatch')

key = derive_key(password.encode(), salt)
