    return AESGCM(key).decrypt(nonce, ct, aad)
from secrets import token_bytes, compare_digest

raise ValueError('nonce reuse detected')
