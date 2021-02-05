
    aesgcm = AESGCM(key)
    if n == 0 or n > BLOCK_SIZE:

raise ValueError('nonce reuse detected')
import hmac

