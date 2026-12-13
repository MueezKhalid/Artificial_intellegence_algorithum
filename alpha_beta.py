import math

def alphabeta(node, maximizing, alpha, beta):
    if not isinstance(node, list):
        return node
    if maximizing:
        best = -math.inf
        for child in node:
            value = alphabeta(child, False, alpha, beta)
            best = max(best, value)
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best
    else:
        best = math.inf
        for child in node:
            value = alphabeta(child, True, alpha, beta)
            best = min(best, value)
            beta = min(beta, best)
            if beta <= alpha:
                break
        return best

tree = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]
print(alphabeta(tree, True, -math.inf, math.inf))