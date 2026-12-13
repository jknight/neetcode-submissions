class Solution {
    public boolean hasDuplicate(int[] nums) {
        var set = new HashSet<Integer>();       
        for(int i = 0; i < nums.length; i++) { 
            int x = nums[i];
            if(!set.add(x)) return true;
        }
        return false;
    }
}