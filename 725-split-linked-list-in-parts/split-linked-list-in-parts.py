class Solution:
    def splitListToParts(self, head: Optional[ListNode], k: int) -> List[Optional[ListNode]]:
        length = 0
        current = head

        while current:
            length += 1
            current = current.next

        part_size = length // k
        extra = length % k

        result = []
        current = head

        for i in range(k):
            part_head = current
            size = part_size + (1 if i < extra else 0)

            for j in range(size - 1):
                if current:
                    current = current.next

            if current:
                next_part = current.next
                current.next = None
                current = next_part

            result.append(part_head)

        return result