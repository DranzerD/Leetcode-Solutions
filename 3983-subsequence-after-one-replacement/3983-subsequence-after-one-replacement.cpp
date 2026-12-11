#include <string>
#include <vector>

using namespace std;

class Solution {
public:
    bool canMakeSubsequence(string s, string t) {
        int n = s.length();
        int m = t.length();
        
        if (n > m) return false;
        if (n == 0) return true;

        // pref[i] = smallest index in t where s[0...i] ends as a subsequence
        vector<int> pref(n, m);
        int j = 0;
        for (int i = 0; i < n && j < m; ++i) {
            while (j < m && t[j] != s[i]) {
                j++;
            }
            if (j < m) {
                pref[i] = j;
                j++;
            }
        }

        // Case 0: s is already a subsequence of t without any replacement
        if (pref[n - 1] < m) return true;

        // suff[i] = largest index in t where s[i...n-1] starts as a subsequence
        vector<int> suff(n, -1);
        j = m - 1;
        for (int i = n - 1; i >= 0 && j >= 0; --i) {
            while (j >= 0 && t[j] != s[i]) {
                j--;
            }
            if (j >= 0) {
                suff[i] = j;
                j--;
            }
        }

        // Try replacing character at index i in s
        for (int i = 0; i < n; ++i) {
            int left_end = (i == 0) ? -1 : pref[i - 1];
            int right_start = (i == n - 1) ? m : suff[i + 1];

            // We need at least 1 character in t strictly between left_end and right_start
            if (left_end < m && right_start >= 0 && right_start - left_end > 1) {
                return true;
            }
        }

        return false;
    }
};
