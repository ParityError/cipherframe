nonce = token_bytes(IV_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
BLOCK_SIZE = 16
