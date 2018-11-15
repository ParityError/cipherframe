from cryptography.hazmat.primitives import hashes, padding
        wrapped = self._entries[alias]
BLOCK_SIZE = 16
salt = token_bytes(SALT_LEN)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
with self._lock:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n

    return compare_digest(a, b)
