
    return sha256(public_key).hexdigest()[:32]

        self._key = key
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = data[-1]
DEFAULT_SCRYPT_P = 1
