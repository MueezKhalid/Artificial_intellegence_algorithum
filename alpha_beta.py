def alpha_beta(node, ismax, alpha, beta):
    if isinstance(node, int):
        return node
    
    if ismax:
        best = -1000

        for child in node:
            value = alpha_beta(child, False, alpha, beta)

            best = max(best,value)
            alpha = max(alpha, best)

            if beta<=alpha:
                break
        return best

    else:
        best = 1000
       
        for child in node:
            value = alpha_beta(child, True, alpha, beta)

            best = min(best, value)
            beta = min(best,beta)
            if beta<=alpha:
                break
        return best


scores = [[9], [1,5], [2,6,3], [0,7,4,8]]
result = alpha_beta(scores, True, -1000, 1000)
print(result)