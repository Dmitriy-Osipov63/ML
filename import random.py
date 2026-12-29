import random
import string

length = 8
seed = 42


def make_code(length, seed):
    generator = random.Random(seed)
    words = string.ascii_letters + string.digits
    return "".join(generator.choice(words) for _ in range(length))