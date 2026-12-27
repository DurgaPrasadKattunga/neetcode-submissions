class Solution {
    public int[] maxSlidingWindow(int[] nums, int k) {
        PriorityQueue<Integer> pq = new PriorityQueue<>((a, b)->Integer.compare(nums[b], nums[a]));
        int n = nums.length;
        int res[] = new int[n - k + 1];
        for(int i = 0;i<n;i++){
            pq.add(i);
            
            while(pq.peek() <= i - k)
                pq.remove();
            if(i >= k - 1)
                res[i - k + 1] = nums[pq.peek()];

        }
        return res;
    }
}
