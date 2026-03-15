def symmetric(king_von):
    if len(king_von) <= 1:
        return True
    if king_von[0] != king_von[-1]:
        return False
    return symmetric(king_von[1:-1])
numbers = [1,2,3,2,1]
if symmetric(numbers):
    print("List is simetric")
else:
    print("List is assimetric")
