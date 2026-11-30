import random


random.seed(1)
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

#Let's do now a better approach to the error, with a fixed learning rate and derivative
#we calculate the intercept's derivative with the new slope value (see then step_3)
def step_2(learning_rate:float, diff:float)->float:
    guessed_slope=0
    guessed_intercept = 0
    mse_final = 10000 #random number.
    derivative_slope = 10000 #random number 
    derivative_intercept = 10000 #random number
    iteration_number = 0

    while abs(derivative_slope)>0.0001 and abs(derivative_intercept)>0.0001:
        derivative_slope = (mse(points, guessed_slope + diff, guessed_intercept) - mse(points, guessed_slope, guessed_intercept))/diff
        step_slope = -learning_rate * derivative_slope

        derivative_intercept = (mse(points, guessed_slope, guessed_intercept + diff) - mse(points, guessed_slope, guessed_intercept))/diff
        step_intercept = -learning_rate * derivative_intercept

        guessed_slope+=step_slope
        guessed_intercept+=step_intercept

        iteration_number+=1

    
    mse_final = mse(points, guessed_slope, guessed_intercept)
    print(f"total iterations: {iteration_number}")

    return mse_final
    

def step_3(learning_rate:float, diff:float)->float:
    guessed_slope=0
    guessed_intercept = 0
    mse_final = 10000 #random number.
    derivative_slope = 10000 #random number 
    derivative_intercept = 10000 #random number
    iteration_number = 0

    while abs(derivative_slope)>0.0001 and abs(derivative_intercept)>0.0001:
        derivative_slope = (mse(points, guessed_slope + diff, guessed_intercept) - mse(points, guessed_slope, guessed_intercept))/diff
        step_slope = -learning_rate * derivative_slope
        guessed_slope+=step_slope #before the next derivative


        derivative_intercept = (mse(points, guessed_slope, guessed_intercept + diff) - mse(points, guessed_slope, guessed_intercept))/diff
        step_intercept = -learning_rate * derivative_intercept

        guessed_intercept+=step_intercept

        iteration_number+=1

    
    mse_final = mse(points, guessed_slope, guessed_intercept)
    print(f"total iterations: {iteration_number}")

    return mse_final

print(step_2(0.05, 0.01))
print(step_3(0.05, 0.01)) #this one takes less iterations, because it goes faster having the updated slope value
#in conventional NNs, with thousands of parameters, it is not a good practice, because
#calculating every parameter has to take into account all the others;
#so step_2 function is better as it allow us to calculate all the derivatives in paralel in a GPU. 