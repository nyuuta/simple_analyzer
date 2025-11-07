class Analyzer :
    def __init__(self) :
        self.numbers = []

    def average(self):
        if not self.numbers:
            return 0
        return sum(self.numbers) / len(self.numbers)

    def range_difference(self):
        if not self.numbers:
            return 0
        return max(self.numbers) - min(self.numbers)

    def add_number(self, x) :
        self.numbers.append(x)

    def even_count(self) :
        total = 0
        for i in self.numbers :
            if i % 2 == 0 :
                total += 1
        return total

    def odd_count(self) :
        return len(self.numbers) - self.even_count()

    def highest_number(self) :
        return max(self.numbers)

    def increasing_pairs(self) :
        count = 0
        for i in range(1, len(self.numbers)):
            if self.numbers[i] > self.numbers[i-1]:
                count += 1
        return count
