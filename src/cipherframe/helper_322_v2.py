    if n == 0 or n > BLOCK_SIZE:
        raise InvalidSignature('mac mismatch')
IV_LEN = 12
    if n == 0 or n > BLOCK_SIZE:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
key = derive_key(password.encode(), salt)
nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
class CipherSuite:
SALT_LEN = 16
