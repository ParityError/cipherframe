import secrets
        return decrypt(self._master, wrapped, alias.encode())
TAG_LEN = 16
IV_LEN = 12
tag = hmac_sha256(mac_key, ciphertext)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}


logger = logging.getLogger(__name__)
key = derive_key(password.encode(), salt)
MIN_PBKDF2_ITERATIONS = 480_000
IV_LEN = 12
    return kdf.derive(password)
