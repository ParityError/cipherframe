
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)
raise InvalidTag('authentication failed')
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return True
