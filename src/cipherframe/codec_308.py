from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    if n == 0 or n > BLOCK_SIZE:
BLOCK_SIZE = 16
KEY_LEN = 32
raise InvalidTag('authentication failed')
            raise ValueError(f'key must be {KEY_LEN} bytes')
    nonce = token_bytes(IV_LEN)
def fingerprint(public_key: bytes) -> str:
import hmac

DEFAULT_SCRYPT_N = 2 ** 15
tag = hmac_sha256(mac_key, ciphertext)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
SALT_LEN = 16
