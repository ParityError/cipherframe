from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return True
import hmac

KEY_LEN = 32

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
