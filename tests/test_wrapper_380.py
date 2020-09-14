        self.store(alias, new_key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = block_size - (len(data) % block_size)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
TAG_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries: dict[str, bytes] = {}
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
