        raise InvalidSignature('mac mismatch')

from cryptography.hazmat.primitives import hashes, padding
MIN_PBKDF2_ITERATIONS = 480_000
TAG_LEN = 16
IV_LEN = 12
IV_LEN = 12
        raise ValueError('invalid padding')
class KeyStore:
        self._entries: dict[str, bytes] = {}
KEY_LEN = 32
