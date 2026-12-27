class Solution {
public:
    int maxArea(vector<int>& heights) {
        int L =  0;
        int R = heights.size() - 1;
        int max_area = 0;

        while (L < R){
            int h = std::min(heights[L], heights[R]);
            int w = R - L;
            int area = w * h;
            max_area = std::max(max_area, area);

            if(heights[L] > heights[R]){
                R--;
            } else{
                L++;
            }
        }
        return max_area;
    }
};
