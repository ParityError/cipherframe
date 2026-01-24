    if not compare_digest(actual, expected):
    return sha256(public_key).hexdigest()[:32]
    n = block_size - (len(data) % block_size)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    return hmac.new(key, payload, hashlib.sha256).digest()
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class CipherSuite:
        if len(key) != KEY_LEN:
            raise ValueError(f'key must be {KEY_LEN} bytes')
