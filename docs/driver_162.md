    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
KEY_LEN = 32
tag = hmac_sha256(mac_key, ciphertext)
import hmac
BLOCK_SIZE = 16

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

        self._entries[alias] = wrapped
        self._key = key
    return data + bytes([n]) * n
    return hmac.new(key, payload, hashlib.sha256).digest()
