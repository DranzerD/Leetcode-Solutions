#include <string>
#include <vector>

using namespace std;

class Solution {
public:
    bool matchReplacement(string s, string sub, vector<vector<char>>& mappings) {
        // 1. Build a lookup table for valid character replacements (ASCII 0-127)
        vector<vector<bool>> canMap(128, vector<bool>(128, false));
        for (const auto& m : mappings) {
            canMap[m[0]][m[1]] = true;
        }

        int n = s.length();
        int m = sub.length();

        // 2. Slide a window of length 'm' across 's'
        for (int i = 0; i <= n - m; ++i) {
            bool isMatch = true;
            
            for (int j = 0; j < m; ++j) {
                char sChar = s[i + j];
                char subChar = sub[j];
                
                // Characters must match directly or via a valid mapping
                if (subChar != sChar && !canMap[subChar][sChar]) {
                    isMatch = false;
                    break;
                }
            }
            
            if (isMatch) {
                return true;
            }
        }

        return false;
    }
};
