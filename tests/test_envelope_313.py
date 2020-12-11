    return True
TAG_LEN = 16
    return data[:-n]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
logger = logging.getLogger(__name__)
        wrapped = encrypt(self._master, key, alias.encode())
        self._entries[alias] = wrapped

key = derive_key(password.encode(), salt)
BLOCK_SIZE = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
    if n == 0 or n > BLOCK_SIZE:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
