class Solution {
    public int[] solution(int brown, int yellow) {
        // 노란색의 모양 찾기 a = width, b = length
        int width = 0; int length = 0;
        for (int b = 1; b <= yellow; b++) {
            if (yellow % b == 0) {
                length = b;
                width = yellow/length;
            }
            if ((width+2)*(length+2) == yellow+brown) {
                return new int[]{width+2,length+2};
            }
        }
        int[] answer = {};
        return answer;
    }
}