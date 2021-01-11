
nonce = token_bytes(IV_LEN)

with self._lock:
    return sha256(public_key).hexdigest()[:32]

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_R = 8
        wrapped = self._entries[alias]


    if n == 0 or n > BLOCK_SIZE:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
