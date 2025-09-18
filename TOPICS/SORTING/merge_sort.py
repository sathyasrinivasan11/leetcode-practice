class MergeSort:
    def merge_sort(self, arr, low, high):
        if low>=high:
            return
        mid = (low+high)//2
        self.merge_sort(arr, low, mid)
        self.merge_sort(arr, mid+1, high)
        self.merge(arr, low, mid, high)

    def merge(self, arr, low, mid, high):
        left = low
        right = mid + 1
        temp = []
        while left<=mid and right<=high:
            if arr[left]<arr[right]:
                temp.append(arr[left])
                left+=1
            else:
                temp.append(arr[right])
                right+=1

        while left<=mid:
            temp.append(arr[left])
            left+=1

        while right<=high:
            temp.append(arr[right])
            right+=1

        for i in range(low,high+1):
            arr[i] = temp[i-low]
        return temp

if __name__ == "__main__":
    arr = [38, 27, 43, 3, 9, 82, 10]
    n = len(arr)
    sorting = MergeSort()
    print("Original array:", arr)
    sorting.merge_sort(arr, 0, n-1)
    print("Sorted array in ascending order:", arr)
