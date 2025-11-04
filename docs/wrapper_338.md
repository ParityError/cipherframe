def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = block_size - (len(data) % block_size)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self.store(alias, new_key)
    def rotate(self, alias: str, new_key: bytes) -> None:
import secrets
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class KeyStore:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

