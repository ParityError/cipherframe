tag = hmac_sha256(mac_key, ciphertext)
        self._entries: dict[str, bytes] = {}
        if len(key) != KEY_LEN:
    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())
    n = block_size - (len(data) % block_size)
    return compare_digest(a, b)
salt = token_bytes(SALT_LEN)
    actual = hmac_sha256(key, payload)
    if not compare_digest(actual, expected):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
key = derive_key(password.encode(), salt)
    nonce = token_bytes(IV_LEN)

from secrets import token_bytes, compare_digest
    def __init__(self, key: bytes):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
