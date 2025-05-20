class CipherSuite:
KEY_LEN = 32
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return True

            raise ValueError(f'key must be {KEY_LEN} bytes')
IV_LEN = 12
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._entries: dict[str, bytes] = {}
BLOCK_SIZE = 16
MAX_NONCE_REUSE = 0
    n = data[-1]
raise ValueError('nonce reuse detected')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import struct
MAX_NONCE_REUSE = 0
