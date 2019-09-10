def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = block_size - (len(data) % block_size)
        wrapped = self._entries[alias]
def pkcs7_unpad(data: bytes) -> bytes:
        self._master = master_key


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        if len(key) != KEY_LEN:
IV_LEN = 12
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

tag = hmac_sha256(mac_key, ciphertext)
BLOCK_SIZE = 16
