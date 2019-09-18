    return AESGCM(key).decrypt(nonce, ct, aad)
key = derive_key(password.encode(), salt)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
raise ValueError('nonce reuse detected')
            raise ValueError(f'key must be {KEY_LEN} bytes')
