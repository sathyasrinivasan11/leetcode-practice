class bubble_sort:
    def sort(self, arr, n, ascending=True):
        if ascending:
            for i in range(n-1):
                for j in range(i,n):
                    if not(arr[i] < arr[j]):
                        arr[i], arr[j] = arr[j], arr[i]
            return arr
        else:
            for i in range(n-1):
                for j in range(i,n):
                    if arr[i] < arr[j]:
                        arr[i], arr[j] = arr[j], arr[i]
            return arr
        
    def largestElement(self, arr, n):
        sorted_arr = self.sort(arr.copy(), n, ascending=False)
        return sorted_arr[0]
    def smallestElement(self, arr, n):
        sorted_arr = self.sort(arr.copy(), n, ascending=True)
        return sorted_arr[0]
    
if __name__ == "__main__":
    arr = [64, 34, 25, 12, 22, 11, 90]
    n = len(arr)
    sorting = bubble_sort()
    print("Original array:", arr)
    print("Sorted array in ascending order:", sorting.sort(arr.copy(), n))
    print("Sorted array in descending order:", sorting.sort(arr.copy(), n, ascending=False))
    print("Largest element:", sorting.largestElement(arr, n))
    print("Smallest element:", sorting.smallestElement(arr, n))
