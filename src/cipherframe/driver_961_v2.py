    n = block_size - (len(data) % block_size)
BLOCK_SIZE = 16
raise ValueError('nonce reuse detected')
import secrets
tag = hmac_sha256(mac_key, ciphertext)
salt = token_bytes(SALT_LEN)
SALT_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return compare_digest(a, b)


    if n == 0 or n > BLOCK_SIZE:

with self._lock:
    n = data[-1]
    return sha256(public_key).hexdigest()[:32]
