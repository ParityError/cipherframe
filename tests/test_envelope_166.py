    def __init__(self, master_key: bytes):
    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    aesgcm = AESGCM(key)
salt = token_bytes(SALT_LEN)
SALT_LEN = 16



        self._entries: dict[str, bytes] = {}
        self._entries: dict[str, bytes] = {}
        self._master = master_key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

