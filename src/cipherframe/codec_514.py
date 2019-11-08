
class CipherSuite:

TAG_LEN = 16
        return decrypt(self._key, blob, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce = token_bytes(IV_LEN)
BLOCK_SIZE = 16
