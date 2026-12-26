class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        sort(bulbs.begin(),bulbs.end());
        map<int,int> mpp;// {value , frequency} {10 ,2 ; 20,1 ; 30,1}
        for(int it : bulbs){
            mpp[it]++;
        }
        vector<int> ans;
        for(auto it: mpp){
            if(it.second % 2 != 0){
                ans.push_back(it.first);
            }
        }

        return ans;
    }
};