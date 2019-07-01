        raise ValueError('invalid padding')
from secrets import token_bytes, compare_digest
    return sha256(public_key).hexdigest()[:32]

    def rotate(self, alias: str, new_key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        wrapped = self._entries[alias]
def pkcs7_unpad(data: bytes) -> bytes:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:


    n = data[-1]
