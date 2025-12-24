# P1: 16946 
# P2: 168627047606506


def puzzle1():
    ''' Note:
    The batteries are arranged into banks; each line of digits in your input 
    corresponds to a single bank of batteries. 
    Within each bank, you need to turn on *exactly two* batteries; the joltage 
    that the bank produces is equal to the number formed by the digits on the 
    batteries you've turned on. For example, if you have a bank like 12345 and 
    you turn on batteries 2 and 4, the bank would produce 24 jolts. 
    (You cannot rearrange batteries.)
    '''
    with open('input.txt', 'r') as file:
        ans = 0
        for line in file:
            s = line.strip()

            # find largest "number" in each list of numbers, basically.
            # Track highest and second highest number. First one must have at least one number after it. 
            highest = [-1,-1]
            for i in range(len(s)):
                num = int(s[i])
                # higher first number AND has another number after it
                if num > highest[0] and i < len(s)-1: 
                    highest[0] = num
                    highest[1] = -1
                elif num > highest[1]:
                    highest[1] = num

            ans += highest[0] * 10 + highest[1]
        return ans



def puzzle2():
    ''' Note:
    Now, you need to make the largest joltage by turning on exactly twelve batteries 
    within each bank.
    The joltage output for the bank is still the number formed by the digits of the 
    batteries you've turned on; the only difference is that now there will be 12 digits 
    in each bank's joltage output instead of two.
    '''
    with open('input.txt', 'r') as file:
        ans = 0
        for line in file:
            s = line.strip()
            
            # countdown idea
            # check for n (12->0) digits after the digit (so space)
            # and find largest num in that chunk
            # ex. 1191555...
            # finds 9 with 11+ values behind it -> uses that...
            # this will always be the largest number.

            # then, just use that digit and move on from there

            # if i check all possible digits one at a time, it will become O(n^2)... but i dont see another way
            highestval = ""
            i = 0
            currhighestindex = -1
            while len(highestval) < 12:
                numslefttoadd = 12 - len(highestval)
                currhighest = -1
                # print(f"bignumber = {highestval}\tcurrhighest = {currhighest}\tnumslefttoadd = {numslefttoadd}")
                while i <= len(s) - numslefttoadd: # make sure there are enough leftover nums
                    if int(s[i]) > int(currhighest): # TODO: NEED A CHECK TO USE 
                        # print(f"Found a bigger number: {s[i]} instead of {currhighest} at index {currhighestindex}")
                        currhighest = s[i]
                        currhighestindex = i
                    i += 1
                highestval += currhighest
                i = currhighestindex + 1
            
            ans += int(highestval)
    return ans
            




if __name__ == '__main__':
    print(f"Puzzle 1 answer:\t{puzzle1()}") # 16946 
    print(f"Puzzle 2 answer:\t{puzzle2()}") # 168627047606506