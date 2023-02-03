    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._master = master_key


from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return kdf.derive(password)
def pkcs7_unpad(data: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:


    def __init__(self, master_key: bytes):
        self._key = key

