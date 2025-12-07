# Puzzle 1: 1139
# Puzzle 2: 6684


def puzzle1():
    ''' Note:
    The actual password is the number of times the dial is left pointing at 0 
    after any rotation in the sequence.
    '''
    dial = 50   # current value dial is pointing to
    count = 0   # answer

    with open('input.txt', 'r') as file:
        for line in file:
            s = line.strip()
            turn = int(s[1:]) * (1 if s[0] == "R" else -1)

            # turn dial and fix rotation
            dial += turn
            dial = dial % 100
            
            # actual password
            if dial == 0:
                count += 1
    
    return count



def puzzle2():
    ''' Note:
    You're actually supposed to count the number of times any click 
    causes the dial to point at 0, regardless of whether it happens 
    during a rotation or at the end of one.
    '''
    dial = 50   # current value dial is pointing to
    count = 0   # answer

    with open('input.txt', 'r') as file:
        for line in file:
            s = line.strip()
            turn = int(s[1:]) * (1 if s[0] == "R" else -1)

            # deal with multiple turns... inefficiently
            if abs(turn) > 100:
                timesPast0 = abs(turn) // 100
                count += abs(timesPast0)
                if turn > 0:
                    turn -= 100 * timesPast0
                else:
                    turn += 100 * timesPast0


            # turn dial and fix rotation
            dialwas0 = True if dial == 0 else False
            dial += turn

            if not dialwas0 and (dial > 99 or dial <= 0):
                count += 1
            dial = dial % 100
            # print(f"{s}\tdial: {dial} \tcount: {count}")
    return count



if __name__ == '__main__':
    print(f"Puzzle 1 answer:\t{puzzle1()}")    # 1139 was correct answer
    print(f"Puzzle 2 answer:\t{puzzle2()}")    # 6684