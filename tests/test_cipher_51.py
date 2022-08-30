    nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:

    n = block_size - (len(data) % block_size)
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_N = 2 ** 15
def constant_time_eq(a: bytes, b: bytes) -> bool:
    n = block_size - (len(data) % block_size)
    if not compare_digest(actual, expected):
class CipherSuite:
