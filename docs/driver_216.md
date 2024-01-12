    return data + bytes([n]) * n
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
raise ValueError('nonce reuse detected')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}

    if not compare_digest(actual, expected):
    n = data[-1]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class KeyStore:
TAG_LEN = 16
class CipherSuite:
def pkcs7_unpad(data: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
salt = token_bytes(SALT_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
nonce = token_bytes(IV_LEN)
