def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import struct
class CipherSuite:
    nonce = token_bytes(IV_LEN)

    return compare_digest(a, b)


    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MIN_PBKDF2_ITERATIONS = 480_000
import struct
