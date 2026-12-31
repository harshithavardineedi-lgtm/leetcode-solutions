class RangeModule:

    def __init__(self):
        self.intervals = []

    def addRange(self, left: int, right: int) -> None:
        result = []
        placed = False

        for l, r in self.intervals:
            if r < left:
                result.append([l, r])

            elif right < l:
                if not placed:
                    result.append([left, right])
                    placed = True
                result.append([l, r])

            else:
                left = min(left, l)
                right = max(right, r)

        if not placed:
            result.append([left, right])

        self.intervals = result

    def queryRange(self, left: int, right: int) -> bool:
        for l, r in self.intervals:
            if l <= left and right <= r:
                return True

            if l > left:
                return False

        return False

    def removeRange(self, left: int, right: int) -> None:
        result = []

        for l, r in self.intervals:
            if r <= left or l >= right:
                result.append([l, r])

            else:
                if l < left:
                    result.append([l, left])

                if r > right:
                    result.append([right, r])

        self.intervals = result