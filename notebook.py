import marimo

__generated_with = "0.23.5"
app = marimo.App(width="medium", auto_download=["html"])


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    import pandas as pd

    return mo, np, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Interpolation vs Regression

    <font color="blue">I. Identify the fundamental difference between interpolation and regression.</font>

    Interpolation is a method used to estimate unknown values that fall between known values only. But we can use Regression to forcast values that's outside the range of collected dataset.

    <font color="blue">II. Explain the advantages and disadvantages of the interpolation.</font>


    | Advantges |
    | :--- |
    | **Exact Data Fitting**: Highly accurate for small, closely spaced datasets and allows for filling missing values, which is efficient when full data tracking is impossible. |
    | Easy to compute and stright forward methods like Lagrange Interpollation, Runga Kutta, Spline Interpolation, Newton's Divided Difference Interpolation.|
    | **No Model Assumption**: Do not need to assume a functional form (like linear or quadratic) beforehand, as the formula is derived to fit the points. |
    | **High Local Accuracy**: Provides precise estimates for unknown values between two close, known points. |


    | Disadvantages |
    | :--- |
    | We have to carefully select the model suitable for the dataset such that it reduces the error |
    | **Poor Extrapolation**: We cannot extend the model for data outide the collected range. |
    | Depending on the interpollation methdo we use soem mathematical computations can not be beformed. eg:- RK1 is not contious and not smooth. so 1st derivative doesnt exists. |
    | **Computational Cost**: High-order polynomial interpolation can become complex to calculate. |
    | **Sensitivity to Noise/Outliers**: If data is noisy, the interpolation function will create erratic, unrealistic, or complex curves (liek Runge's phenomenon/polynomial oscillations) to match the noise. |
    | **No Generalization**: Interpolation does not uncover the underlying trend or "pattern" of the data; it only fits the points. |
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <font color="blue">III. Explain the advantages and disadvantages of the regression.</font>

    | Advantages |
    | :--- |
    | **Handles Noisy Data**: The best-fit approach ignores random errors, smoothing the curve to show the underlying trend rather than fitting the noise. |
    | **Generalization and Insight**: It provides a formula that generalizes the data's behavior, allowing for insights into the relationship between variables. |
    | Commonly used techniques like linear regression are computationally efficient. |
    | Regression is generally more stable and less affected by single outliers than interpolation. |
    | Can extrapolate to nearby values |

    | Disadvantages |
    | :--- |
    | **Not Exact**: Because it focuses on the overall trend, regression rarely passes through all—or sometimes any—of the individual data points. |
    | **Requires Model Selection**: The user must choose the correct type of regression (linear, quadratic, etc.), and a wrong choice can lead to a bad fit. |
    | **Underfitting Risks**: If the chosen model is too simple (e.g., a straight line for a curved relationship), it fails to capture the true trend. |
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <font color="blue">IV. Assume that you have some data points within a given time interval. You need(𝑦(𝑡)) (𝑡) to predict the values beyond that time interval. What is the technique you use𝑦 (interpolation or regression)?</font>

    Regression

    Reason - Can extrapolate to nearby values
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <font color="blue">V. How do outliers and noise in the data affect interpolation?</font>

    If data is noisy, the interpolation function will create erratic, unrealistic, or complex curves (liek Runge's phenomenon/polynomial oscillations) to match the noise.

    <font color="blue">VI. How do outliers and noise in the data affect regression?</font>

    The best-fit approach ignores random errors, smoothing the curve to show the underlying trend rather than fitting the noise.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Least Squares Regression

    I. Answer the following questions based on the concepts of Least square regression.

    <font color="blue">(a). What is Least Squares Regression, and what is its primary objective?</font>

    Least Squares Regression is a method used to determine the best-fit line or model for a given set of data by ( primary objective: ) minimizing the sum of the squares of the residuals.

    <font color="blue">(b) How does Least Squares Regression find the line of best fit in a linear regression model?</font>

    By minimizing the sum of the squared vertical distances (residuals) between the observed data points and the line.

    <font color="blue">(c) In Least Squares Regression, how are the coefficients (slope and intercept) of a straight line estimated?</font>

    The goal is to find the values of 𝑎 and 𝑏 that minimize the Residual Sum of Squares (RSS) between the observed values (𝑌𝑖 ) and the predicted values.

    Mean Deviation Form:
    $$b = \frac{\sum_{i=1}^n (X_i - \bar{X})(Y_i - \bar{Y})}{\sum_{i=1}^n (X_i - \bar{X})^2}$$

    Sum of Squares Shorthand:
    $$b = \frac{S_{xy}}{S_{xx}}$$

    Covariance Form:
    $$b = \frac{Cov(X, Y)}{Var(X)}$$

    $$a = \bar{Y} - b\bar{X}$$

    <font color="blue">(d) What are the assumptions of Least Squares Regression?</font>

    a. Linearity in Parameters: The relationship between the independent (x) and dependent (y) variables is linear in the form of  𝑌 = 𝑎 + 𝑏𝑋 + 𝜖, specifically in the parameters.

    b. Homoscedasticity (Constant Variance): The variance of the residuals (errors) is constant across all levels of the independent variables.

    c. No Autocorrelation (Independence): Observations of the error term are uncorrelated with each other. This is common in time series data.

    d. No Multicollinearity: Independent variables should not be too highly correlated with one another.

    e. Normal Distribution of Residuals: For valid hypothesis testing and confidence intervals, the residuals should follow a normal distribution.

    <font color="blue">(e) What is the significance of the residual sum of squares (RSS) in Least Squares Regression?</font>

    Function that Least Squares (OLS) minimizes to determine the best-fitting line or hyperplane.

    <font color="blue">(f) What is “mean absolute error”?</font>

    Absolute differences between the predicted values ( \bar{𝑌𝑖} ) and the actual values (𝑌𝑖)

    <font color="blue">(g) How is the quality of a Least Squares Regression model evaluated using mean absolute error?</font>

    MAE is calculated as the average of the absolute differences between the predicted values ( ത𝑌𝑖 ) and the actual values (𝑌𝑖 ). So by reducing the MAE as much as possible, we can reduce the gap batween predicted vs actual values and bring which interms reduces the error. Low Absolute error means a high quality model.

    II. Consider the simple harmonic motion of an object attached to a spring. The time period (T) of the motion is given by the following equation.

    $$T = 2\pi \sqrt{\frac{m}{k}}$$

    Here, $m$ is the mass of the object and $k$ is the spring constant.

    <font color="blue">(a) Rewrite the above expression in linear form ($y = bx$).</font>

    $$T^2 = \frac{4\pi^2}{k}m$$

    This is in the form $y = bx$, where $y = T^2$ and $x = m$ (with slope $b = \frac{4\pi^2}{k}$).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <font color="blue">(b) Find the spring constant ($k$) using NumPy and a least squares fit based on the data in Table 1.</font>
    """)
    return


@app.cell
def _(np):
    m = np.array([0.1, 0.3, 0.5, 0.7, 0.9, 1.1, 1.3, 1.5, 1.7, 1.9]) # mass in kg
    T = np.array([1.4, 2.4, 3.1, 3.7, 4.2, 4.6, 5.1, 5.4, 5.7, 6.14]) # Time period in s
    return T, m


@app.cell
def _(T, m, np):
    T_squared = T**2 # y-axis

    # least squares fit
    slope, intercept = np.polyfit(m, T_squared, 1)

    # Calculate the spring constant (k)
    k = (4 * np.pi**2) / slope

    print(f"Calculated Slope (b): {slope:.4f} s^2/kg")
    print(f"Calculated Intercept: {intercept:.4f} s^2")
    print(f"Estimated Spring Constant (k): {k:.4f} N/m")
    return T_squared, intercept, slope


@app.cell
def _(T_squared, intercept, m, plt, slope):
    plt.figure(figsize=(8, 5))
    plt.scatter(m, T_squared, color='blue', label='Experimental Data (Table 1)')

    # Cbest fit line
    fit_line = slope * m + intercept
    plt.plot(m, fit_line, color='red', label=f'Least Squares Fit (y = {slope:.2f}x + {intercept:.2f})')

    plt.xlabel('Mass $m$ (kg)', fontsize=12)
    plt.ylabel('Period Squared $T^2$ ($s^2$)', fontsize=12)
    plt.title('Least Squares Fit: $T^2$ vs $m$', fontsize=14)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.3)
    plt.show()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Polynomial Regression

    **I. Answer the following questions based on the concepts of Polynomial Regression.**

    <font color="blue">(a) What is Polynomial Regression, and how does it differ from Least Squares Regression?</font>

    Polynomial regression is an extended method of the least squares regresson where, the 1st order polynomial regression is same as the least squares regression. In polynomial regression we can fit our data for a higher degree polynimal of the form 𝑌 = 𝛽0 + 𝛽1*𝑋 + 𝛽2*𝑋2 + ⋯ + 𝛽𝑑*𝑋𝑑 + 𝜖

    <font color="blue">(b) How does Polynomial Regression model the relationship between variables?</font>

    For polynomial regression, we transform the original variable 𝑋 into polynomial features of the equation in the form 𝑌 = 𝛽0 + 𝛽1*𝑋 + 𝛽2*𝑋2 + ⋯ + 𝛽𝑑*𝑋𝑑 + 𝜖. and then write the Design matrix.

    $$\boldsymbol{X} = \begin{bmatrix}
    1 & X_1 & X_1^2 & \dots & X_1^d \\
    1 & X_2 & X_2^2 & \dots & X_2^d \\
    \vdots & \vdots & \vdots & \ddots & \vdots \\
    1 & X_n & X_n^2 & \dots & X_n^d
    \end{bmatrix}
    \qquad
    \boldsymbol{Y} = \begin{bmatrix}
    Y_1 \\
    Y_2 \\
    \vdots \\
    Y_m
    \end{bmatrix}
    \qquad
    \boldsymbol{\beta} = \begin{bmatrix}
    \beta_0 \\
    \beta_1 \\
    \beta_2 \\
    \vdots \\
    \beta_d
    \end{bmatrix}$$

    <font color="blue">(c) What is the degree of a polynomial in Polynomial Regression, and what does it represent?</font>

    The degree of a polynomial in polynomial regression is the highest exponent (power) of the independent variable (x) in the regression equation.

    <font color="blue">(d) How are the coefficients of a polynomial equation estimated in Polynomial Regression?</font>

    The coefficients are estimated by minimizing the Residual Sum of Squares (RSS). The general polynomial regression equation for a single observation is:

    $$Y_i = \beta_0 + \beta_1 X_i + \beta_2 X_i^2 + \dots + \beta_d X_i^d + \epsilon_i$$

    In matrix notation, the error term (residuals) can be written as:

    $$\epsilon = Y - X\beta$$

    The Residual Sum of Squares (RSS) is the sum of the squared errors, which can be rewritten using matrices as follows:

    $$RSS = \epsilon^T \epsilon = ‖ϵ‖² = (Y - X\beta)^T (Y - X\beta)$$

    It's just the dot product of the vector with itself, which is exactly how the squared modulus/norm computed.

    To find the coefficients $\beta$ that minimize the RSS, we take the derivative (gradient) of the RSS with respect to $\beta$ and set it to zero:

    $$\frac{\partial RSS}{\partial \beta} = \frac{\partial}{\partial \beta} \left[ (Y - X\beta)^T (Y - X\beta) \right] = 0$$

    Solving this derivative yields the **Normal Equation**, which provides the final formula to calculate the coefficients:

    $$\beta = (X^T X)^{-1} X^T Y$$

    * **The Design Matrix ($X$)**: In any regression model, $X$ is the Design Matrix. However, in *Polynomial Regression* specifically, because the columns represent increasing powers of the same variable ($1, x, x^2, x^3, \dots, x^d$), this specific type of matrix is called a **Vandermonde Matrix**.
    * **The Moore-Penrose Pseudoinverse ($(X^T X)^{-1} X^T$)**: With non-square matrices, usually cannot divide or find a direct inverse. The operation $(X^T X)^{-1} X^T$ is the mathematical workaround for this. It is called the Moore-Penrose Pseudoinverse (often written as $X^+$). Thus, the equation is often shortened to $\beta = X^+ Y$.
    * **The Gram Matrix ($X^T X$)**: The intermediate matrix $X^T X$ that we have to invert is called the **Gramian matrix** (or Gram matrix). In the context of regression, it represents the variance and covariance of our polynomial features.

    <font color="blue">(e) What is mean squared error?</font>

    MSE of an estimator measures the average of the squares of the errors. i.e. the average squared difference between the estimated values and the true value.
    <font color="blue">(f) How is the quality of a Polynomial Regression model evaluated using mean squared error?</font>
    A **lower MSE** indicates a higher quality model because it means the polynomial curve is passing closer to the actual data.

    **Selecting the Best Degree:** MSE is used as a metric to compare polynomials of different degrees (e.g., Degree 2 vs. Degree 3). The degree that yields the lowest MSE on a **testing/validation dataset** is evaluated as the highest quality model.

    **Identifying Overfitting:** Quality evaluation requires checking the MSE on both *training* data and *unseen testing* data.

    <font color="blue">(g) How does the choice of polynomial degree impact the model's performance and complexity?</font>

    Higher the degree of the polynomial its Interpolation error decreases but the the extrapollation error increases due to the Runges effect or the polynomial oscillating effect. Also higher degree polynomials increases the complexity of the model and so takes lots of time and computational power to solve.

    <font color="blue">(h) How can overfitting be addressed in Polynomial Regression?</font>

     If a polynomial degree is too high, the training MSE will drop to near zero, but the testing MSE will skyrocket. This indicates a low-quality, **overfitted** model. Therefore, a high-quality model is one that minimizes MSE on *new* data, proving it captures the true trend.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **II. In a particle accelerator experiment, the momentum ($p$) of accelerated particles is measured at different velocities ($u$) in relevant units. The following data is collected:**

    $$u = [0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0]$$
    $$p = [1.3, 2.7, 4.9, 8.1, 12.5, 18.9, 27.3, 37.7, 50.1, 64.5]$$

    Based on particle physics, the relativistic-momentum equation is given by:

    $$p = \gamma m u$$

    where

    $$\gamma = \frac{1}{\sqrt{1 - \frac{u^2}{c^2}}}$$

    Here, $u$ is the velocity of the particle, $c$ is the speed of light, and $m$ is the rest mass of an electron.

    (a) Use polynomial regression and mean squared error to find the best degree of polynomial for the above data.
    """)
    return


@app.cell
def _(np):
    from numpy.polynomial import Polynomial
    from scipy import constants

    u = np.array([0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0])
    p = np.array([1.3, 2.7, 4.9, 8.1, 12.5, 18.9, 27.3, 37.7, 50.1, 64.5])

    degrees = range(1, 8)
    mses = []

    for deg in degrees:
        fitted = Polynomial.fit(u, p, deg)
        mse = np.mean((p - fitted(u))**2)
        mses.append(mse)
        print(f"deg={deg}  MSE={mse:.6f}")

    best_deg = degrees[np.argmin(mses)]
    print(f"\nBest degree: {best_deg}")
    return Polynomial, best_deg, constants, degrees, p, u


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (b) By plotting the original data and polynomial curves with different degrees, prove your answer for part (a) is correct.
    """)
    return


@app.cell
def _(Polynomial, degrees, np, p, plt, u):
    def _():
        plt.figure(figsize=(10, 6))
        u_smooth = np.linspace(0.2, 2.0, 300)

        plt.scatter(u, p, color='black', zorder=5, label='Data')
        for deg in degrees:
            fitted = Polynomial.fit(u, p, deg)
            plt.plot(u_smooth, fitted(u_smooth), label=f'deg={deg}')

        plt.legend()
        plt.xlabel('u')
        plt.ylabel('p')
        plt.title('Polynomial fits of different degrees')
        return plt.show()

    _()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (c) Estimate the coefficients and write down the equation of the best-fit polynomial.
    """)
    return


@app.cell
def _(Polynomial, best_deg, p, u):
    best_poly = Polynomial.fit(u, p, best_deg)
    print(f"\nBest-fit polynomial coefficients: {best_poly.convert().coef}")
    print(f"Polynomial: {best_poly}")
    return (best_poly,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (d) Find $p$ when $u = 0.9c$.
    """)
    return


@app.cell
def _(best_poly, constants):
    u_pred = 0.9 * constants.c
    p_pred = best_poly(u_pred)
    print(f"\np at u=0.9c: {p_pred:.4f}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 4. Lagrange Polynomial interpolation

    (a).
    Given n+1 data points, there exists exactly one polynomial of degree ≤ n that passes through all of them. lagrage polynomial interpolation is used to construct a polynomial P(x) that passes exactly through all given data points (𝑥𝑖, 𝑦𝑖).

    (b).

    The Lagrange polynomial takes the form:

    $$P(x) = \sum_{i=0}^{n-1} y_i L_i(x)$$

    for a set of data points:

    $$(x_i, y_i) = \{(x_1, y_1),\ (x_2, y_2),\ (x_3, y_3),\ \ldots,\ (x_n, y_n)\}$$

    | $x_i$ | $x_1$ | $x_2$ | $x_3$ | $\cdots$ | $x_(n)$ | $x_(n+1)$ |
    |--------|--------|--------|--------|----------|----------|----------|
    | $y_i$ | $y_1$ | $y_2$ | $y_3$ | $\cdots$ | $y_(n)$ | $y_(n+1)$ |

    where each basis polynomial is defined as:

    $$L_i(x) = \prod_{\substack{j=0 \\ j \neq i}}^{n-1} \frac{x - x_j}{x_i - x_j}$$

    (c).

    $$L_i(x) = \prod_{\substack{j=0 \\ j \neq i}}^{n} \frac{x - x_j}{x_i - x_j}$$

    Each lagrange basis function generate a unique smaller polynomilas.

    (d).

    property is:

    $$L_i(x_j) = \begin{cases} 1 & \text{if } j = i \\ 0 & \text{if } j \neq i \end{cases}$$

    So when we evaluate P(x) at a data point $x_i$, every term vanishes except the `i`-th one, leaving just $y_i$. This is what guarantees exact interpolation at every data point, each basis function "activates" only at its own point and is zero everywhere else.

    (e). After obtainign the P(x) we can estimate the points that are within the range of the the data and get an estimate. Since P(x) pass thorugh all data points,

    (f).
    - Runge's Phenomenon - wild oscillations near the ends of higher degreee polynomals.
    - High-degree Lagrange polynomials are numerically unstable
    - Evaluating the polynomial at a new point costs O(n²) - therefore new data points require full computation of the polynimila. and there aere easy to compute methods like Newton's divided differences.
    - Overfitting - in the presence of noice. The algorithm fit noice.
    - Poor Extrapolation.
    - Equally spaced nodes perform poorly.
    - Changign one data point affect the whole polynomial and need to compute the whole polynomial.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    II. A ball is shot vertically upwards, and its height (h) in meters above the ground is
    recorded at different time intervals (t) in seconds. The recorded data is as follows:

    t = [0, 1, 2, 3, 4, 5]

    h = [0, 5, 20, 45, 80, 125]

    a. Construct the Lagrange interpolating polynomial based on the given data points
    """)
    return


@app.cell
def _():
    def lag_poly():

        import numpy as np
        from scipy.interpolate import lagrange

        t = np.array([0, 1, 2, 3, 4, 5])
        h = np.array([0, 5, 20, 45, 80, 125])

        poly = lagrange(t, h)

        return poly


    print("Polynomial:\n", lag_poly())
    return (lag_poly,)


@app.cell
def _(lag_poly):
    from sympy import symbols, Poly, nsimplify, pretty

    t_sym = symbols('t')
    coeffs = [float(round(c)) for c in lag_poly().coeffs]
    expr = sum(c * t_sym**i for i, c in enumerate(reversed(coeffs)))

    print(pretty(expr))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    b. Print the coefficients of the above polynomial.
    """)
    return


@app.cell
def _(lag_poly):
    print("Coefficients (high→low degree):", lag_poly().coeffs)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    c. Calculate the mean squared error for the above polynomial.
    """)
    return


@app.cell
def _():
    def _():
        import numpy as np
        from scipy.interpolate import lagrange

        t = np.array([0, 1, 2, 3, 4, 5])
        h = np.array([0, 5, 20, 45, 80, 125])

        poly = lagrange(t, h)

        h_pred = poly(t)
        mse = np.mean((h - h_pred) ** 2)

        print("Actual values:   ", h)
        print("Predicted values:", np.round(h_pred, 4))
        return print("MSE:             ", round(mse, 6))

    _()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    There fore the most appropriate way is actually find new data points and as actual values and then comapre them with the existing lagrange polynomial. Basicaly divide data points to sets of test and train data points.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    d. Plot the original data and polynomial curve found against the time intervals
    """)
    return


@app.cell
def _(lag_poly):
    def _():
        import numpy as np
        import matplotlib.pyplot as plt
        from scipy.interpolate import lagrange

        t = np.array([0, 1, 2, 3, 4, 5])
        h = np.array([0, 5, 20, 45, 80, 125])

        t_new = np.arange(t.min(), t.max()+0.1, 0.1)

        plt.scatter(t, h, label='data', c="red", marker='s')
        plt.plot(t_new, lag_poly()(t_new), label='Polynomial')

        plt.legend()
        return plt.show()

    _()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    e. Estimate the velocity of the ball at time 𝑡 = 2. 5 seconds.
    """)
    return


@app.cell
def _(lag_poly):
    t_2_5 = lag_poly()(2.5)
    print(f"Est.Velocity at t=2.5 s : {t_2_5:.4} ms-1")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. Linear Interpolation
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <font color="blue">a. What is the underlying assumption behind linear interpolation?</font>

    Linear interpolation involves connecting two adjacent known data points with a straight line. (only 2 adjacent points).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <font color="blue">b. How does linear interpolation estimate values between two known data points?</font>

    Given two known points (𝑥0, 𝑦0) and 𝑥1, 𝑦1 , the linear interpolation formula for a point 𝑥 is:

    Using the slope of the straight line,

    $$\frac{y-y_0}{x - x_0} = \frac{y_1-y_0}{x_1 - x_0}$$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <font color="blue">c. Can linear interpolation be used to estimate values outside the range of the given data points? Why or why not?</font>

    Actually this interpolation can be also called as the simplest form or simplest lagrange polynomial which is between 2 points. There fore same limitations as lagrange polynomial still affect, which are:

    - Poor Extrapolation
    - No Error Guarantee Without Derivative Info.
    - Overfitting to Local Behavior.
    - No Global Structure Awareness Like Lagrange.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <font color="blue">d. How does the distance between the target position and the known data points affect the accuracy of linear interpolation?</font>

    The farther the target point is from the known data points, the less accurate the interpolation becomes.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <font color="blue">e. What are the limitations of linear interpolation in capturing complex or nonlinear relationships in the data?</font>

    1. Linear interpolation draws a straight line between every pair of points. Cannot interpolate or capture curves.
    2. At every data point, the slope abruptly changes direction, creating sharp corners (kinks). This means,
        - The first derivative is discontinuous at nodes.
        - The second derivative doesn't exist at nodes.
    3. If data points are far apart, the straight-line segments deviate significantly from the true curve.
    4. Each linear segment only uses two neighboring points therefore it has no awareness of the broader trend.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <font color="blue">f. How can you determine whether linear interpolation is appropriate for a given set of data?</font>

    - Visual Inspection - Try to draw a strightline segment though the data points, ff the points appear to follow a straight line or nearly straight segments then the linear interpolation might be suitable.
    - Numerical validation:
        - Relative RMSE — If relative RMSE is small (e.g. < 5% of the data range), linear interpolation is suitable.
        - R² — If R² is close to 1, the linear fit explains the data well and linear interpolation is appropriate.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <font color="blue">II. Use the interp1d function from the spicy.interpolate module to solve the problem in question 5-II. Compare your answers from Lagrange and linear interpolations.</font>
    """)
    return


@app.cell
def _():
    def _():
        import numpy as np
        from scipy.interpolate import interp1d, lagrange

        t = np.array([0, 1, 2, 3, 4, 5])
        h = np.array([0, 5, 20, 45, 80, 125])

        line = interp1d(t, h)
        poly = lagrange(t, h)
        h_pred = line(t)

        # RMSE and Relative RMSE
        rmse = np.sqrt(np.mean((poly - h_pred)**2))
        relative_rmse = rmse / (h.max() - h.min()) * 100  # as percentage

        # R²
        ss_res = np.sum((poly - h_pred)**2)
        ss_tot = np.sum((poly - h.mean())**2)
        r2 = 1 - ss_res / ss_tot

        print(f"RMSE:          {round(rmse, 6)}")
        print(f"Relative RMSE: {round(relative_rmse, 4)} %")
        print(f"R²:            {round(r2, 6)}")

    _()
    return


@app.cell
def _():
    def _():
        import numpy as np
        import matplotlib.pyplot as plt
        from scipy.interpolate import lagrange

        t = np.array([0, 1, 2, 3, 4, 5])
        h = np.array([0, 5, 20, 45, 80, 125], dtype=float)

        # Linear interpolation — straight line between first and last point only
        slope = (h[-1] - h[0]) / (t[-1] - t[0])
        line = lambda x: h[0] + slope * (x - t[0])

        # Lagrange polynomial
        poly = lagrange(t, h)

        t_new = np.linspace(t.min(), t.max(), 300)

        # Metrics at intermediate points
        h_linear   = line(t)
        h_lagrange = poly(t)

        rmse = np.sqrt(np.mean((h - h_linear)**2))
        relative_rmse = rmse / (h.max() - h.min()) * 100
        ss_res = np.sum((h - h_linear)**2)
        ss_tot = np.sum((h - h.mean())**2)
        r2 = 1 - ss_res / ss_tot

        print(f"RMSE:          {round(rmse, 6)}")
        print(f"Relative RMSE: {round(relative_rmse, 4)} %")
        print(f"R²:            {round(r2, 6)}")

        # Plot
        plt.figure(figsize=(8, 5))
        plt.scatter(t, h, color='black', zorder=5, label='Data points')
        plt.plot(t_new, line(t_new),  label='Linear (endpoints only)', linestyle='--', color='steelblue')
        plt.plot(t_new, poly(t_new),  label='Lagrange polynomial',     linestyle='-',  color='tomato')
        plt.xlabel('t')
        plt.ylabel('h')
        plt.title('Linear vs Lagrange Interpolation')
        plt.legend()
        plt.grid(True, linestyle=':', alpha=0.6)
        plt.tight_layout()
        plt.show()

    _()
    return


@app.cell
def _():
    def _():
        import numpy as np
        import matplotlib.pyplot as plt
        from scipy.interpolate import lagrange

        t = np.array([0, 1, 2, 3, 4, 5])
        h = np.array([0, 5, 20, 45, 80, 125], dtype=float)

        # Linear fit through ALL points (degree 1 polynomial least squares)
        coeffs = np.polyfit(t, h, deg=1)
        line = np.poly1d(coeffs)

        # Lagrange polynomial
        poly = lagrange(t, h)

        t_new = np.linspace(t.min(), t.max(), 300)

        # Metrics
        h_linear   = line(t)
        h_lagrange = poly(t)

        rmse = np.sqrt(np.mean((h - h_linear)**2))
        relative_rmse = rmse / (h.max() - h.min()) * 100
        ss_res = np.sum((h - h_linear)**2)
        ss_tot = np.sum((h - h.mean())**2)
        r2 = 1 - ss_res / ss_tot

        print(f"RMSE:          {round(rmse, 6)}")
        print(f"Relative RMSE: {round(relative_rmse, 4)} %")
        print(f"R²:            {round(r2, 6)}")

        # Plot
        plt.figure(figsize=(8, 5))
        plt.scatter(t, h, color='black', zorder=5, label='Data points')
        plt.plot(t_new, line(t_new), label='Linear fit (polyfit deg=1)', linestyle='--', color='steelblue')
        plt.plot(t_new, poly(t_new), label='Lagrange polynomial',        linestyle='-',  color='tomato')
        plt.xlabel('t')
        plt.ylabel('h')
        plt.title('Linear Fit vs Lagrange Interpolation')
        plt.legend()
        plt.grid(True, linestyle=':', alpha=0.6)
        plt.tight_layout()
        plt.show()

    _()
    return


if __name__ == "__main__":
    app.run()
