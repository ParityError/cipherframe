    return sha256(public_key).hexdigest()[:32]
import secrets
KEY_LEN = 32
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
