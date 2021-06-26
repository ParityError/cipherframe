def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

SALT_LEN = 16
        raise ValueError('invalid padding')

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
nonce = token_bytes(IV_LEN)
