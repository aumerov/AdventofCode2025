# P1: 44487518055
# P2: 


def puzzle1():
    ''' Note:
    Since the young Elf was just doing silly patterns, you can find the invalid IDs by 
    looking for **any ID which is made only of some sequence of digits repeated twice.**
    So, 55 (5 twice), 6464 (64 twice), and 123123 (123 twice) would all be invalid IDs.
    None of the numbers have leading zeroes; 0101 isn't an ID at all.
    What do you get if you add up all of the invalid IDs?
    '''
    with open('input.txt', 'r') as file:
        wholefile = file.read()
        items = wholefile.replace('\n', '').split(',') # list of ID ranges
        
        ans = 0

        for item in items:
            left, right = item.split('-')

            # naive solution
            for num in range(int(left), int(right) + 1):
                s = str(num)
                if len(s) % 2 != 0:
                    continue
                half = len(s) // 2
                if s[:half] == s[half:]:
                    ans += num
        return ans



def puzzle2():
    ''' Note:
    Now, an ID is invalid if it is made only of some sequence of digits repeated at least twice. 
    So, 12341234 (1234 two times), 123123123 (123 three times), 1212121212 (12 five times), 
    and 1111111 (1 seven times) are all invalid IDs.
    '''
    with open('input.txt', 'r') as file:
        wholefile = file.read()
        items = wholefile.replace('\n', '').split(',') # list of ID ranges

        ans = 0

        for item in items:
            left, right = item.split('-')

            for num in range(int(left), int(right) + 1):
                s = str(num)

                # check all possible block sizes
                for size in range(1, len(s) // 2 + 1):
                    if len(s) % size == 0:
                        blocks = len(s) // size
                        if s == s[:size] * blocks and blocks >= 2:
                            # repeating ID
                            print(f"repeating ID: {s}")
                            ans += int(s)
                            break

    return ans  # 69200784806 too high



if __name__ == '__main__':
    print(f"Puzzle 1 answer:\t{puzzle1()}") # 44487518055
    print(f"Puzzle 2 answer:\t{puzzle2()}") # 53481866137