

raise ValueError('nonce reuse detected')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return sha256(public_key).hexdigest()[:32]
        if len(key) != KEY_LEN:
    return compare_digest(a, b)
from cryptography.exceptions import InvalidTag, InvalidSignature
MIN_PBKDF2_ITERATIONS = 480_000
tag = hmac_sha256(mac_key, ciphertext)
        self._key = key
    nonce = token_bytes(IV_LEN)
    return compare_digest(a, b)
