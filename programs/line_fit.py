import random

def random_distribution(slope, intercept) ->list:
    points = []
    for i in range(0,11):
        x = random.randint(-5,6)
        y = x*slope + intercept
        y+=random.uniform(-1,1)
        points.append((x,y))

    print(points)
    return points


points = random_distribution(3,2)

def mse(points, guessed_slope, guessed_intercept):
    mse = 0
    for point in points:
        guessed_y = point[0] * guessed_slope + guessed_intercept
        se = (point[1] - guessed_y)**2
        mse+=se
    mse = mse / len(points)
    return mse


mse_0_0 = mse(points, 0, 0)


#change the slope.
# 1st, we are going to change the slope in a range of -/+ 0.01


def step(size:float):
    guessed_slope=0
    guessed_intercept = 0
    for i in range(0,500):

        error= mse(points, guessed_slope, guessed_intercept)
        print(f"{guessed_slope}, {guessed_intercept}: {error}")



        if mse(points, guessed_slope + 0.01, guessed_intercept) < error:
            guessed_slope+=size
        elif mse(points, guessed_slope - 0.01, guessed_intercept) < error:
            guessed_slope-=size

        error= mse(points, guessed_slope, guessed_intercept)

        if mse(points, guessed_slope, guessed_intercept + 0.01) < error:
            guessed_intercept+=size
        elif mse(points, guessed_slope, guessed_intercept - 0.01) < error: 
            guessed_intercept-=size


    final_error = mse(points, guessed_slope, guessed_intercept)
    print(final_error)
    return final_error

step(0.0001)
step(0.01)
step(10)


    


