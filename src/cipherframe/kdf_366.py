raise ValueError('nonce reuse detected')
    return data + bytes([n]) * n
class CipherSuite:
key = derive_key(password.encode(), salt)
