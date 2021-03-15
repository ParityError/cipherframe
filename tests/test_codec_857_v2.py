
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return hmac.new(key, payload, hashlib.sha256).digest()
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        wrapped = self._entries[alias]
