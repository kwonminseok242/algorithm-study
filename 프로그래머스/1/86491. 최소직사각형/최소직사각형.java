import java.util.Arrays;
import java.util.*;

class Solution {
    public int solution(int[][] sizes) {
        int answer = 0;
        int width = 0;
        int length = 0;
        
        for (int[] card : sizes){
            if (card[0] < Math.max(card[0],card[1])) {
                int temp = card[0];
                card[0] = card[1];
                card[1] = temp;
            }
            if (width < card[0]) {
                width = card[0];
            }
            if (length < card[1]){
                length = card[1];
            }
            }
        answer = width*length;
        return answer;
        } 
    }