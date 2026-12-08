class Solution {
public:
    int minimumAverageDifference(vector<int>& nums) {
        long long sum = 0, prefixSum = 0;
        long long minDiff = LLONG_MAX;
        int result = 0;
        int n = nums.size();
        for (int x : nums)
            sum += x;
        for (int i = 0; i < n; i++) {
            prefixSum += nums[i];
            long long leftAvg = prefixSum / (i + 1);
            long long rightAvg = (i == n - 1) ? 0 : (sum - prefixSum) / (n - i - 1);
            long long diff = abs(leftAvg - rightAvg);
            if (diff < minDiff) {
                minDiff = diff;
                result = i;
            }
        }
        return result;
    }
};