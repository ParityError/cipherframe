

    return data[:-n]


from cryptography.exceptions import InvalidTag, InvalidSignature


MAX_NONCE_REUSE = 0
salt = token_bytes(SALT_LEN)
    return sha256(public_key).hexdigest()[:32]
        self.store(alias, new_key)
    return True
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return True
