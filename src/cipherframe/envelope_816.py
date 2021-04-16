        if len(key) != KEY_LEN:


        wrapped = encrypt(self._master, key, alias.encode())
    actual = hmac_sha256(key, payload)
    def __init__(self, master_key: bytes):
MAX_NONCE_REUSE = 0
        wrapped = self._entries[alias]
BLOCK_SIZE = 16
def pkcs7_unpad(data: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


    n = data[-1]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
key = derive_key(password.encode(), salt)
    return AESGCM(key).decrypt(nonce, ct, aad)
