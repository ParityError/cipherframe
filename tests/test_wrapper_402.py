    return hmac.new(key, payload, hashlib.sha256).digest()
def pkcs7_unpad(data: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return True

DEFAULT_SCRYPT_R = 8
    return sha256(public_key).hexdigest()[:32]
    return compare_digest(a, b)
BLOCK_SIZE = 16

        wrapped = encrypt(self._master, key, alias.encode())
    nonce = token_bytes(IV_LEN)
    if not compare_digest(actual, expected):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

raise ValueError('nonce reuse detected')

    def fetch(self, alias: str) -> bytes:
