import numpy as np
from scipy.linalg import solve_discrete_are

A = np.array([[1, 1],
              [0, 1]])

B = np.array([[0.5],
              [1]])


def objective(solution):

    q1, q2, r = solution

    Q = np.array([[q1, 0],
                  [0, q2]])

    R = np.array([[r]])

    try:
        P = solve_discrete_are(A, B, Q, R)

        K = np.linalg.inv(R + B.T @ P @ B) @ B.T @ P @ A

        x = np.array([[1.0],
                      [1.0]])

        total_cost = 0

        for i in range(200):

            u = -K @ x

            cost = (x.T @ Q @ x + u.T @ R @ u)[0, 0]

            total_cost += cost

            x = A @ x + B @ u

            if np.linalg.norm(x) > 1e6:
                return 1e12

        return total_cost

    except:
        return 1e12


N = 20
iterations = 100

lower_bounds = np.array([0.1, 0.1, 0.01])
upper_bounds = np.array([100, 100, 10])

dimensions = 3

wolves = []

for i in range(N):
    wolf = np.random.uniform(lower_bounds, upper_bounds)
    wolves.append(wolf)


for iteration in range(iterations):

    fitness = []

    for wolf in wolves:
        fitness.append(objective(wolf))

    sorted_indices = sorted(
        range(N), key=fitness.__getitem__
    )

    alpha = wolves[sorted_indices[0]].copy()
    beta = wolves[sorted_indices[1]].copy()
    delta = wolves[sorted_indices[2]].copy()

    a = 2 - (2 * iteration / iterations)

    new_wolves = []

    for wolf in wolves:

        X_values = []

        leaders = [alpha, beta, delta]

        for leader in leaders:

            r1 = np.random.random(dimensions)
            r2 = np.random.random(dimensions)

            A_coeff = 2 * a * r1 - a
            C_coeff = 2 * r2

            D = np.abs(C_coeff * leader - wolf)

            X = leader - A_coeff * D

            X_values.append(X)

        new_position = (
            X_values[0] + X_values[1] + X_values[2]
        ) / 3

        new_position = np.maximum(
            new_position, lower_bounds
        )

        new_position = np.minimum(
            new_position, upper_bounds
        )

        new_wolves.append(new_position)

    wolves = new_wolves


fitness = []

for wolf in wolves:
    fitness.append(objective(wolf))

best_index = fitness.index(min(fitness))
best_solution = wolves[best_index]

q1, q2, r = best_solution

print("Optimal LQR Parameters")
print("Q Matrix:")
print(np.array([[q1, 0], [0, q2]]))

print("R Matrix:")
print(np.array([[r]]))

print("Minimum LQR Cost:", fitness[best_index])
