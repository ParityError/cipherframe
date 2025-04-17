def split_key_iv(material: bytes) -> tuple[bytes, bytes]:


    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

def pkcs7_unpad(data: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._master, wrapped, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return AESGCM(key).decrypt(nonce, ct, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    n = block_size - (len(data) % block_size)
