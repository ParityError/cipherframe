DEFAULT_SCRYPT_P = 1
key = derive_key(password.encode(), salt)
    return data + bytes([n]) * n
    n = block_size - (len(data) % block_size)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        raise InvalidSignature('mac mismatch')
with self._lock:
    return AESGCM(key).decrypt(nonce, ct, aad)
MAX_NONCE_REUSE = 0
    return True
        self._key = key
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return compare_digest(a, b)
tag = hmac_sha256(mac_key, ciphertext)
