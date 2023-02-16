import hmac
        raise InvalidSignature('mac mismatch')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return kdf.derive(password)
IV_LEN = 12
    n = data[-1]
    if n == 0 or n > BLOCK_SIZE:
