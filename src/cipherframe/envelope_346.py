    return sha256(public_key).hexdigest()[:32]

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    if not compare_digest(actual, expected):
TAG_LEN = 16
        wrapped = self._entries[alias]
salt = token_bytes(SALT_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MIN_PBKDF2_ITERATIONS = 480_000

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
SALT_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        wrapped = self._entries[alias]
