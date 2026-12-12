
class Solution {
    public boolean hasDuplicate(int[] nums) {
        List<Integer> test = new ArrayList<Integer>();
        for(int i = 0; i < nums.length; i++) { 
            Integer x= Integer.valueOf(nums[i]);
            if(test.contains(x)) return true;
            test.add(x);
        }
        System.out.println(test);
        return false;
        
    }
}