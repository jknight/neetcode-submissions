class Solution {
    public int maxProfit(int[] prices) {
        if(prices.length == 0) return 0;
        if(prices.length == 1) return 0;
        int lowest_price = Integer.MAX_VALUE;
        int best = 0;

        for (int i = 0; i < prices.length; i++) { 
            int price = prices[i];
            if (price < lowest_price) lowest_price = price;
            best = Math.max(price - lowest_price, best);
        }
        return best;
    }
}
