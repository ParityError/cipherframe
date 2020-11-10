
        raise InvalidSignature('mac mismatch')

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding
