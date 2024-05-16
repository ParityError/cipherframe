DEFAULT_SCRYPT_P = 1
        self.store(alias, new_key)
    def __init__(self, key: bytes):
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = block_size - (len(data) % block_size)
    return AESGCM(key).decrypt(nonce, ct, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        raise ValueError('invalid padding')
        wrapped = encrypt(self._master, key, alias.encode())


    def fetch(self, alias: str) -> bytes:
        self._entries[alias] = wrapped
        if len(key) != KEY_LEN:
        return decrypt(self._key, blob, aad)
        wrapped = encrypt(self._master, key, alias.encode())
class CipherSuite:
        self._master = master_key
