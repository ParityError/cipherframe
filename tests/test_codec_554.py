    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]
        wrapped = encrypt(self._master, key, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

        self._master = master_key

    return sha256(public_key).hexdigest()[:32]
    actual = hmac_sha256(key, payload)
    actual = hmac_sha256(key, payload)
    return compare_digest(a, b)
    n = block_size - (len(data) % block_size)
raise ValueError('nonce reuse detected')
import hashlib
