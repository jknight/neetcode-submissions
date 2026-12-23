class Solution {
    /*
    // Min-heap (default)
    PriorityQueue<Integer> minHeap = new PriorityQueue<>();
    // Max-heap
    PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Comparator.reverseOrder());
    */
    public int findKthLargest(int[] nums, int k) {
        var q = new PriorityQueue<Integer>();
        for(int i = 0; i < nums.length; i++) { 
            int num = nums[i];
            if(q.size() < k)
                q.add(num);
            else if (q.peek() < num) { 
                q.poll();
                q.add(num);
            }
        }  
        //return q.peek();
        return q.poll();
    }
}
