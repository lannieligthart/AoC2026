
def is_prime(number):
    divisors = 0
    for i in range(1, number+1):
        if number % i == 0:
            divisors += 1
    if divisors == 2:
        return True
    else:
        return False


def step(day, month, direction, n):
    if direction == "N":
        month = (month - n) % 12
    elif direction == "S":
        month = (month + n) % 12
    elif direction == "E":
        day = (day + n) % 31
    elif direction == "W":
        day = (day - n) % 31
    if day == 0:
        day = 31
    if month == 0:
        month = 12
    return (day, month)


month = 1
day = 1

primes = []
for i in range(9000):
    if is_prime(i):
        primes.append(i)

i = 0
for i in range(len(primes)):
    n = primes[i]
    directions = ["E", "S", "W", "N"]
    direction = directions[i % 4]
    day, month = step(day, month, direction, n)
    i += 1
    if (day, month) == (5, 12):
        print(f"Het is nu 5 december! Na {i} stappen!")
        break



