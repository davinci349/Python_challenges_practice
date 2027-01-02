# 1a.Basic Arithmetic Operations
def cal(m, n):

    return m * n // 2 % 7  # return int(m * n // 2 % 7) is the same. 

print(cal(6, 7))


# 1b.Statistics
def calc_sum_and_count_all_numbers_div_by_2_or_7(max_exclusive):
    
    count = 0
    sum = 0

    for i in range(1, max_exclusive):
        if i % 2 == 0 or i % 7 ==0:
            count += 1
            sum += i

    print("Count:", count)
    print("Sum:", sum)
    # return {"sum": sum, "count": count}, it is even clearer to use a dictionary.

print(calc_sum_and_count_all_numbers_div_by_2_or_7(15)) 


# 1c.Even or Odd Number
def is_even_or_odd(n):
    if n % 2 == 0:
        print(n, "is even")
    else:
        print(n, "is odd")

print(is_even_or_odd(5))
      