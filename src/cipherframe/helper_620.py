    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
salt = token_bytes(SALT_LEN)
    nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
key = derive_key(password.encode(), salt)
from cryptography.hazmat.backends import default_backend
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
    def rotate(self, alias: str, new_key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._master, wrapped, alias.encode())
raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
