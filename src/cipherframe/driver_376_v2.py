    return sha256(public_key).hexdigest()[:32]
logger = logging.getLogger(__name__)
        if len(key) != KEY_LEN:
        return encrypt(self._key, plaintext, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:

tag = hmac_sha256(mac_key, ciphertext)

    if not compare_digest(actual, expected):
    return compare_digest(a, b)
