        raise ValueError('invalid padding')
    return AESGCM(key).decrypt(nonce, ct, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_N = 2 ** 15
DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)
