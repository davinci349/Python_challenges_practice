# Prime Numbers simple implementation
def check_prime(n):
    for i in range(2, n // 2 + 1):
        if n % i == 0:
            return False
    return True

def is_prime(n):

    return [i for i in range(2, n + 1) if check_prime(i)]


print(is_prime(15))  # Output: [2, 3, 5, 7, 11, 13] 



# Using sieve of Eratosthenes 
def calc_primes_up_to(max_value):
    sieve = [True for _ in range(0, max_value + 1)]
    prime_list = []
    for i in range(2, max_value // 2 + 1):
        if check_prime(i):
            prime_list.append(i)
            eliminate_multiples(sieve, i)
    return build_primes_list(sieve)

def eliminate_multiples(sieve, prime):
    for i in range(prime + prime, len(sieve), prime):
        sieve[i] = False
    

def build_primes_list(sieve):
    primes_list =[]
    for i in range(2, len(sieve)):
        if sieve[i]:
            primes_list.append(i)
    return primes_list


print(calc_primes_up_to(15)) # Output: [2, 3, 5, 7, 11, 13]