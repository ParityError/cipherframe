def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return compare_digest(a, b)
    if not compare_digest(actual, expected):
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return kdf.derive(password)
class KeyStore:
    n = block_size - (len(data) % block_size)
logger = logging.getLogger(__name__)
