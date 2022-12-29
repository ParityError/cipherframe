def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    if n == 0 or n > BLOCK_SIZE:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise InvalidTag('authentication failed')
    n = block_size - (len(data) % block_size)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)



    return True

    def __init__(self, master_key: bytes):
KEY_LEN = 32
tag = hmac_sha256(mac_key, ciphertext)



    def __init__(self, key: bytes):
        raise InvalidSignature('mac mismatch')
        wrapped = self._entries[alias]
        self._entries[alias] = wrapped
