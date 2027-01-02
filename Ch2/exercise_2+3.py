# exercise_2: Number as Text
def number_as_text(n):
    remaining_key = n
    text = ""

    while  remaining_key > 0:
        key = (remaining_key % 10)
        remaining_key = remaining_key // 10
        text = number_to_text_mapping[key] + " " + text
    
    return text.strip()


number_to_text_mapping = {
    0: "ZERO", 1: "ONE", 2: "TWO", 3: "THREE", 4: "FOUR", 5: "FIVE",
    6: "SIX", 7: "SEVEN", 8: "EIGHT", 9: "NINE" 
}


print(number_as_text(1988))  # Output: "ONE NINE EIGHT EIGHT"



# exercise_3: Perfect Numbers
def find_proper_real_divisors(n):
    factors = []
    
    for i in range(1, n):
        if n % i == 0:
            factors.append(i)
    
    return factors

def is_perfect_number(n):
    divisors = find_proper_real_divisors(n)
    sum_of_divisors = sum(divisors)
    
    return sum_of_divisors == n


print(is_perfect_number(28))  # Output: True

# Using list comprehensions exercise_3:
def calc_perfect_numbers_comprehension(n):
    return[i for i in range(1, n+1) if is_perfect_number(i)]


print(calc_perfect_numbers_comprehension(30))  # Output: [6, 28, 496, 8128]
