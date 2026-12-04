
# Лабораторная работа 11. Кучи

class BinaryHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        i = len(self.heap) - 1

        # Поднимаем элемент на нужное место
        while i > 0:
            parent = (i - 1) // 2
            if self.heap[parent] <= self.heap[i]:
                break
            self.heap[parent], self.heap[i] = self.heap[i], self.heap[parent]
            i = parent

    def get_min(self):
        if not self.heap:
            return None
        return self.heap[0]

    def extract_min(self):
        if not self.heap:
            return None

        result = self.heap[0]
        last = self.heap.pop()

        if self.heap:
            self.heap[0] = last
            i = 0

            # Восстанавливаем порядок в куче
            while True:
                left = 2 * i + 1
                right = 2 * i + 2
                smallest = i

                if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
                    smallest = left

                if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
                    smallest = right

                if smallest == i:
                    break

                self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
                i = smallest

        return result

    def merge(self, other):
        for value in other.heap[:]:
            self.insert(value)
        other.heap.clear()


# Левосторонняя куча
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.rank = 1


class LeftistHeap:
    def __init__(self):
        self.root = None

    def get_rank(self, node):
        if node is None:
            return 0
        return node.rank

    def merge_nodes(self, a, b):
        if a is None:
            return b
        if b is None:
            return a

        if a.value > b.value:
            a, b = b, a

        a.right = self.merge_nodes(a.right, b)

        # Проверяем левостороннее свойство
        if self.get_rank(a.left) < self.get_rank(a.right):
            a.left, a.right = a.right, a.left

        a.rank = self.get_rank(a.right) + 1
        return a

    def insert(self, value):
        new_node = Node(value)
        self.root = self.merge_nodes(self.root, new_node)

    def get_min(self):
        if self.root is None:
            return None
        return self.root.value

    def extract_min(self):
        if self.root is None:
            return None

        result = self.root.value
        self.root = self.merge_nodes(self.root.left, self.root.right)
        return result

    def merge(self, other):
        if self is other:
            return
        self.root = self.merge_nodes(self.root, other.root)
        other.root = None


# Проверка двоичной кучи
print("Двоичная куча")

heap1 = BinaryHeap()
heap2 = BinaryHeap()

for x in [10, 4, 15, 2, 8]:
    heap1.insert(x)

for x in [7, 1, 12]:
    heap2.insert(x)

print("Первая куча:", heap1.heap)
print("Вторая куча:", heap2.heap)
print("Минимум:", heap1.get_min())
print("Удалили:", heap1.extract_min())

heap1.merge(heap2)
print("После слияния:", heap1.heap)


# Проверка левосторонней кучи
print("\nЛевосторонняя куча")

left1 = LeftistHeap()
left2 = LeftistHeap()

for x in [10, 4, 15, 2, 8]:
    left1.insert(x)

for x in [7, 1, 12]:
    left2.insert(x)

print("Минимум первой кучи:", left1.get_min())
print("Удалили:", left1.extract_min())

left1.merge(left2)
print("Минимум после слияния:", left1.get_min())

print("Извлекаем элементы по порядку:")
while left1.get_min() is not None:
    print(left1.extract_min(), end=" ")
print()
