class Solution {
public:
    void rotate(vector<vector<int>>& matrix) {
        //transpose
        for (int i = 0; i < matrix.size(); i ++){
            for (int j = i + 1; j < matrix[0].size(); j ++){
                std::swap(matrix[i][j], matrix[j][i]);
            }
        }

        //horizontal flip

        for (auto& row : matrix){
            std::reverse(row.begin(), row.end());
        }


    }
};
