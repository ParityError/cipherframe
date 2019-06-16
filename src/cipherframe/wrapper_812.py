from secrets import token_bytes, compare_digest

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_N = 2 ** 15
        raise InvalidSignature('mac mismatch')
