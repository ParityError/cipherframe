    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = self._entries[alias]
    aesgcm = AESGCM(key)
    def __init__(self, master_key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
    return True
MIN_PBKDF2_ITERATIONS = 480_000
        self._master = master_key
        wrapped = encrypt(self._master, key, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

key = derive_key(password.encode(), salt)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
