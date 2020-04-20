    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    n = block_size - (len(data) % block_size)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
salt = token_bytes(SALT_LEN)
        self._entries[alias] = wrapped
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = self._entries[alias]
        self._master = master_key
    if not compare_digest(actual, expected):
def pkcs7_unpad(data: bytes) -> bytes:


SALT_LEN = 16

        raise ValueError('invalid padding')
class KeyStore:
        self._master = master_key
    aesgcm = AESGCM(key)
