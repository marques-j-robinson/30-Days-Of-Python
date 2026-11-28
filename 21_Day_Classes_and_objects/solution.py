import statistics


class Statistics:
    def __init__(self, data):
        self.data = data

    def describe(self):
        print('Count:', self.count())
        print('Sum: ', self.sum())
        print('Min: ', self.min())
        print('Max: ', self.max())
        print('Range: ', self.range())
        print('Mean: ', self.mean())
        print('Median: ', self.median())
        print('Mode: ', self.mode())
        print('Standard Deviation: ', self.std())
        print('Variance: ', self.var())
        print('Frequency Distribution: ', self.freq_dist())

    def count(self):
        return len(self.data)

    def sum(self):
        return sum(self.data)

    def min(self):
        return min(self.data)

    def max(self):
        return max(self.data)

    def range(self):
        return self.max() - self.min()

    def mean(self):
        return statistics.mean(self.data)

    def median(self):
        return statistics.median(self.data)

    def mode(self):
        return statistics.mode(self.data)

    def std(self):
        return statistics.stdev(self.data)

    def var(self):
        return statistics.variance(self.data)

    def freq_dist(self):
        res = []
        
        for n in self.data:
            cur = n
            if cur in [i[1] for i in res]:
                pass
            else:
                count = len([i for i in self.data if i == cur])
                percent = count/self.count()*100
                res.append((percent, cur))

        return sorted(res, key=lambda x: x[0], reverse=True)


ages = [31, 26, 34, 37, 27, 26, 32, 32, 26, 27, 27, 24, 32, 33, 27, 25, 26, 38, 37, 31, 34, 24, 33, 29, 26]

data = Statistics(ages)
data.describe()