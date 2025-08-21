Simple ML: Life Satisfaction vs GDP (tiny linear regression)
Hey! This is a super chill, beginner-friendly mini project to kick off your ML journey. It loads a small CSV, plots a scatter, fits a straight line with scikit-learn, and makes one prediction. That’s it. Short, sweet, and confidence-boosting.

What this does
Grabs a dataset (GDP per capita vs life satisfaction)

Plots the data so you can “see” the trend

Fits a line using LinearRegression

Predicts life satisfaction for a new GDP value

What’s going on under the hood (in plain words)
We have dots on a 2D plane: x = GDP per person, y = life satisfaction score.

We try to draw the “best” straight line through those dots so the line gets as close as possible to all points on average.

“Best” here means “least squares”: the line that minimizes the sum of squared vertical distances between points and the line.

Manual math vibes: slope and intercept by hand
If you want to ditch the library magic and compute the same line manually, you can. For a simple straight line y = m x + b:

m is the slope (how steep the line is).

b is the intercept (where it hits the y-axis when x=0).

Given n data points (x1,y1), (x2,y2), …, (xn,yn):
Given n data points (x1,y1), (x2,y2), …, (xn,yn):

Compute the averages:

x̄ = mean of all x’s

ȳ = mean of all y’s

Compute the slope (m):

m = sum((xi − x̄)(yi − ȳ)) / sum((xi − x̄)²)

Compute the intercept (b):

b = ȳ − m x̄

That’s literally what linear regression does for one feature. If you plug in the same X and y as the script, your m and b will match what the model learned (up to tiny rounding differences). Then your prediction for a new x (say GDP = 37,655.2) is:

y_pred = m * 37,655.2 + b

Boom—same result as model.predict([[37655.2]]).

