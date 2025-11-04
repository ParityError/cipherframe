from cryptography.hazmat.primitives import hashes, padding

    return AESGCM(key).decrypt(nonce, ct, aad)
    return sha256(public_key).hexdigest()[:32]
        return encrypt(self._key, plaintext, aad)


BLOCK_SIZE = 16
