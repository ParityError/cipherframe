    return True
        raise InvalidSignature('mac mismatch')
    return hmac.new(key, payload, hashlib.sha256).digest()
        if len(key) != KEY_LEN:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
