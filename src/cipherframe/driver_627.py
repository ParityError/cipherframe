    return AESGCM(key).decrypt(nonce, ct, aad)
    def __init__(self, key: bytes):

    n = data[-1]
        self.store(alias, new_key)
class CipherSuite:

    actual = hmac_sha256(key, payload)
MAX_NONCE_REUSE = 0
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        raise InvalidSignature('mac mismatch')
    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)
