class Solution {
    /*
    // Min-heap (default)
    PriorityQueue<Integer> minHeap = new PriorityQueue<>();
    // Max-heap
    PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Comparator.reverseOrder());
    */
    public int findKthLargest(int[] nums, int k) {
        var seen = new PriorityQueue<Integer>();
        for(int num: nums) { 
            if (seen.size() < k) { 
                seen.add(num);
            } else if (seen.peek() < num) { 
                seen.poll();
                seen.add(num);
            }
        }
        return seen.poll();
    }
}
