def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MIN_PBKDF2_ITERATIONS = 480_000
nonce = token_bytes(IV_LEN)
    return kdf.derive(password)
        raise ValueError('invalid padding')
class KeyStore:
    return sha256(public_key).hexdigest()[:32]
TAG_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    if not compare_digest(actual, expected):
        self._entries: dict[str, bytes] = {}
raise InvalidTag('authentication failed')
