from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hmac
