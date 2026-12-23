class Solution {
    public int[] twoSum(int[] nums, int target) {
        var seen = new HashMap<Integer, Integer>(); // compliment => index
        for(int i = 0; i < nums.length; i++) { 
            int num = nums[i];
            int compliment = target - num;
            Integer test = seen.get(compliment);

            if(test != null) { 
                return new int[]{ test, i};
            }
            seen.put(num, i);
        }
        return new int[]{};
    }
}
