
class Solution {
    public boolean hasDuplicate(int[] nums) {
        /* works
        List<Integer> test = new ArrayList<Integer>();
        for(int i = 0; i < nums.length; i++) { 
            int x = nums[i];
            if(test.contains(x)) return true;
            test.add(x);
        }
        return false;
        */

        // Better
        //Set<Integer> seen = new HashSet<>(nums.length * 2);
        Set<Integer> seen = new HashSet<>();
        for (int n : nums) {
            if (!seen.add(n)) return true;  // add() returns false if already present
        }
        return false;
    }
}