'''
Performing insertion sort. Check if the left element is greater than the right element, if so swap them.'''
class insertion_sort:
    def sort(self, arr, n, ascending=True):
        if ascending:
            for i in range(n-1):
                j=i
                
                while(j>0 and arr[j-1]>arr[j]):
                    arr[j], arr[j-1] = arr[j-1], arr[j]
                    j-=1
        else:
            for i in range(n-1):
                j=n-i-1
                while(j>0 and arr[j-1]<arr[j]):
                    arr[j], arr[j-1] = arr[j-1], arr[j]
                    j-=1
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
    sorting = insertion_sort()
    print("Original array:", arr)
    print("Sorted array in ascending order:", sorting.sort(arr.copy(), n))
    print("Sorted array in descending order:", sorting.sort(arr.copy(), n, ascending=False))
    print("Largest element:", sorting.largestElement(arr, n))
    print("Smallest element:", sorting.smallestElement(arr, n))
