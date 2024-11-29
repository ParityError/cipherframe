
    n = block_size - (len(data) % block_size)

    return sha256(public_key).hexdigest()[:32]
        self._entries[alias] = wrapped


    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:
            raise ValueError(f'key must be {KEY_LEN} bytes')
class CipherSuite:
tag = hmac_sha256(mac_key, ciphertext)
IV_LEN = 12
