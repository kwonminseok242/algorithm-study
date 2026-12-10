import java.util.List;
import java.util.ArrayList;
import java.util.stream.IntStream;
class Solution {
    public int[] solution(int[] answers) {
        int[][] patterns = {
            {1, 2, 3, 4, 5},
            {2, 1, 2, 3, 2, 4, 2, 5},
            {3, 3, 1, 1, 2, 2, 4, 4, 5, 5}
        };
        int[] score = new int[3];
        
        for (int j = 0; j<answers.length; j++) {
            for (int i = 0; i<3; i++){
                if (answers[j] == patterns[i][j%patterns[i].length]){
                    score[i]++;
                }
            }
        }
        int max = IntStream.of(score).max().getAsInt();
        
        List<Integer> list = new ArrayList<>();
        for (int i = 0; i < 3; i++) {
            if (score[i] == max) list.add(i + 1);
        }
        int[] answer = new int[list.size()];
        for (int i = 0; i < list.size(); i++) answer[i] = list.get(i);
        return answer;
        
    }
}