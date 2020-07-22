    return compare_digest(a, b)
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.exceptions import InvalidTag, InvalidSignature
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())
from secrets import token_bytes, compare_digest


    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return encrypt(self._key, plaintext, aad)
