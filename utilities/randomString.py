import random
import string

def random_string_generator(size=5, chars=string.ascii_lowercase + string.digits):
    """
    Generates a random string of given size using provided chars.
    Default: 5 characters of lowercase + digits
    """
    return ''.join(random.choice(chars) for x in range(size))
