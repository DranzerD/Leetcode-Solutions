class Solution {
public:
    int secondHighest(string s) {
        int largest = -1, secondLargest = -1;

        for (char c : s) {
            if (!isdigit(c)) continue;

            int digit = c - '0';
            if (digit > largest) {
                secondLargest = largest;
                largest = digit;
            } else if (digit < largest && digit > secondLargest) {
                secondLargest = digit;
            }
        }
        return secondLargest;
    }
};