# https://www.hackerrank.com/challenges/counting-valleys/problem?isFullScreen=true&h_l=interview&playlist_slugs%5B%5D=interview-preparation-kit&playlist_slugs%5B%5D=warmup
#
# Complete the 'sockMerchant' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER n
#  2. INTEGER_ARRAY ar
#


def sockMerchant(n, ar) -> int:
    calcetines_sueltos = set()
    total_pares_calcetines = 0

    for calcetin in ar:
        if calcetin in calcetines_sueltos:
            total_pares_calcetines += 1
            calcetines_sueltos.remove(calcetin)
        else:
            calcetines_sueltos.add(calcetin)

    return total_pares_calcetines


if __name__ == "__main__":
    # fptr = open(os.environ['OUTPUT_PATH'], 'w')

    # n = int(input().strip())

    # ar = list(map(int, input().rstrip().split()))
    n = 9
    ar = [10, 20, 20, 10, 10, 30, 50, 10, 20]
    result = sockMerchant(n, ar)

    # fptr.write(str(result) + '\n')

    # fptr.close()
