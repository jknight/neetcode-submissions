/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */

class Solution {
    public List<List<Integer>> levelOrder(TreeNode root) {
        List<List<Integer>> res = new ArrayList<>();
        if(root == null) return res;
        
        var q = new ArrayDeque<TreeNode>();
        q.add(root);
        while(q.size() > 0) { 
            var level= new ArrayList<Integer>();
            int size = q.size();
            for(int i = 0; i < size; i++) { 
                var node = q.pollFirst();
                if(node != null) { 
                    level.add(node.val);
                    if(node.left != null) q.add(node.left);
                    if(node.right != null) q.add(node.right);
                }
            }
            if(level.size() > 0) { 
                res.add(level);
            }
        }
        return res;
    }
}
