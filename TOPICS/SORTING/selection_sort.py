'''Selection Sort Implementation in Python
for each element in the array, find the minimum/maximum element in the unsorted part of the array and swap it with the first unsorted element.
'''
class selection_sort:
    def sort(self, arr, n, ascending=True):
        for i in range(n - 1):
            if ascending:
                mini = i
                for j in range(i, n):
                    if arr[j] < arr[mini]:
                        mini = j
                arr[i], arr[mini] = arr[mini], arr[i]
            else:
                maxi = i
                for j in range(i, n):
                    if arr[j] > arr[maxi]:
                        maxi = j
                arr[i], arr[maxi] = arr[maxi], arr[i]
        return arr

    def largestElement(self, arr, n):
        sorted_arr = self.sort(arr.copy(), n, ascending=False)
        return sorted_arr[0]

    def smallestElement(self, arr, n):
        sorted_arr = self.sort(arr.copy(), n, ascending=True)
        return sorted_arr[0]


if __name__ == "__main__":
    arr = [64, 25, 12, 22, 11]
    n = len(arr)
    sorting = selection_sort()
    print("Original array:", arr)
    print("Sorted array in ascending order:", sorting.sort(arr.copy(), n))
    print(
        "Sorted array in descending order:",
        sorting.sort(arr.copy(), n, ascending=False),
    )
    print("Largest element:", sorting.largestElement(arr, n))
    print("Smallest element:", sorting.smallestElement(arr, n))
