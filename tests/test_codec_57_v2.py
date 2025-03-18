class KeyStore:


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

        self._entries[alias] = wrapped
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        wrapped = self._entries[alias]
    if n == 0 or n > BLOCK_SIZE:
    aesgcm = AESGCM(key)
        return encrypt(self._key, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
