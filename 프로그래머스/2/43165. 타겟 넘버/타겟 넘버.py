def solution(numbers, target):
    def dfs(index, total):
        if (index == len(numbers)):
            if target == total:
                return 1
            else:
                return 0
        
        return dfs(index+1, total + numbers[index]) + dfs(index+1, total - numbers[index])
        
    return dfs(0,0)