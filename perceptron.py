X = [[1, 1], [1, -1], [-1, 1], [-1, -1]]

T = [1, -1, -1, -1]

w1 = 0
w2 = 0
b = 0
alpha = 1


def activation(y_in):
    if y_in > 0:
        return 1
    elif y_in < 0:
        return -1
    else:
        return 0


for epoch in range(20):

    errors = 0

    for i in range(len(X)):

        x1, x2 = X[i]
        t = T[i]

        y_in = x1 * w1 + x2 * w2 + b

        y = activation(y_in)

        if y != t:

            w1 = w1 + alpha * t * x1
            w2 = w2 + alpha * t * x2
            b = b + alpha * t

            errors += 1

    print("Epoch:", epoch + 1)
    print("w1:", w1, "w2:", w2, "Bias:", b)
    print("Errors:", errors)

    if errors == 0:
        break


print("Final Weights:", w1, w2)
print("Final Bias:", b)