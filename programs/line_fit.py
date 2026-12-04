import random
from re import X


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
def step_2(learning_rate:float, diff:float)->tuple:
    guessed_slope=0
    guessed_intercept = 0
    mse_final = 10000 #random number.
    derivative_slope = 10000 #random number 
    derivative_intercept = 10000 #random number
    iteration_number = 0

    while abs(derivative_slope)>0.0001 or abs(derivative_intercept)>0.0001:
        #while both derivatives still being a big number
        derivative_slope = (mse(points, guessed_slope + diff, guessed_intercept) - mse(points, guessed_slope, guessed_intercept))/diff
        step_slope = -learning_rate * derivative_slope

        derivative_intercept = (mse(points, guessed_slope, guessed_intercept + diff) - mse(points, guessed_slope, guessed_intercept))/diff
        step_intercept = -learning_rate * derivative_intercept

        guessed_slope+=step_slope
        guessed_intercept+=step_intercept

        iteration_number+=1

    
    mse_final = mse(points, guessed_slope, guessed_intercept)
    print(f"total iterations: {iteration_number}")

    return mse_final, guessed_slope, guessed_intercept
    


def step_3(learning_rate:float, diff:float)->tuple:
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

    return mse_final, guessed_slope, guessed_intercept

print(step_2(0.05, 0.000001))
print(step_3(0.05, 0.000001)) #this one takes less iterations, because it goes faster having the updated slope value
#in conventional NNs, with thousands of parameters, it is not a good practice, because
#calculating every parameter has to take into account all the others;
#so step_2 function is better as it allow us to calculate all the derivatives in paralel in a GPU. 

def gradient_check(points, guessed_slope, guessed_intercept, h):
        numeric_slope = (mse(points, guessed_slope + h, guessed_intercept) - mse(points, guessed_slope, guessed_intercept))/h
        numeric_intercept = (mse(points, guessed_slope, guessed_intercept + h) - mse(points, guessed_slope, guessed_intercept))/h

        return numeric_slope, numeric_intercept

#the last way of doing the derivative: 
def analytic_derivative(points, guessed_slope, guessed_intercept) ->tuple:
    total_sl = 0
    total_inc = 0

    num_sl, num_int = gradient_check(points, guessed_slope, guessed_intercept, 0.01)
    for point in points:  
        u = (point[0]*guessed_slope + guessed_intercept - point[1])
        outside_derivative = 2* u
        inside_derivative_slope = point[0]
        inside_derivative_increment = 1
        derivative_inc = outside_derivative*inside_derivative_increment #chain rule
        derivative_sl = outside_derivative*inside_derivative_slope
        total_sl +=derivative_sl
        total_inc += derivative_inc

    avg_sl = total_sl / len(points)
    avg_inc = total_inc / len(points)


    print(avg_sl, num_sl)
    print(avg_inc, num_int)

    return avg_sl, avg_inc

an_sl, an_int = analytic_derivative(points, 1, 0)
for h in (0.01, 0.000001):
    num_sl, num_int = gradient_check(points, 1, 0, h)
    print(h, an_sl, num_sl, an_int, num_int)



#finally, step_2 but using the analytic derivative:
def step_2_analytic(learning_rate:float)->tuple:
    guessed_slope=0
    guessed_intercept = 0
    mse_final = 10000 #random number.
    derivative_slope = 10000 #random number 
    derivative_intercept = 10000 #random number
    iteration_number = 0

    while abs(derivative_slope)>0.0001 or abs(derivative_intercept)>0.0001:
        #while both derivatives still being a big number


        derivative_slope, derivative_intercept = analytic_derivative(points, guessed_slope, guessed_intercept)
        step_intercept = -learning_rate * derivative_intercept
        step_slope = -learning_rate * derivative_slope
        guessed_slope+=step_slope
        guessed_intercept+=step_intercept

        iteration_number+=1

    
    mse_final = mse(points, guessed_slope, guessed_intercept)
    print(f"total iterations: {iteration_number}")

    return mse_final, guessed_slope, guessed_intercept
        
        
step_2_analytic(0.01)