        self._entries: dict[str, bytes] = {}
nonce = token_bytes(IV_LEN)
        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._entries: dict[str, bytes] = {}
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_N = 2 ** 15


import hmac
        self._master = master_key
