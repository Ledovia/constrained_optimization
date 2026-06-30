from scipy.optimize import linprog


def optimize(p):

    #1. to maximize profit, we multiply coefficients by -1
    c = [-x for x in p['objective_function']]

    #2. Define left-hand side (LHS) coefficients for inequalities
    a = p['left_hand_inequalities']

    #3. Define right-hand side (RHS) coefficients
    b = p['right_hand_inequalities']

    #4. Define the variable bounds (non negative x >= 0, y >= 0)
    x_bounds = (0,None)
    y_bounds = (0,None)

    #4 Solve the linear programming problem
    result = linprog(c, A_ub= a, b_ub=b, bounds =[x_bounds, y_bounds], method='highs')

    if result.success:

        return{
              "optimal_no_chairs" : round(result.x[0]),
              "optimal_no_tables" : round(result.x[1]),
              "max_weekly_profits" : round(-result.fun) 
        }
    else:
        return f"optimization failed : {result.message}"