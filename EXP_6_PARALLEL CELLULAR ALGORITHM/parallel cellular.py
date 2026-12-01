import numpy as np

np.random.seed(42)

num_variants = 100

X = np.random.uniform(-1, 1, (num_variants, 2))

y = 0.2 + 0.7 * X[:, 0] - 0.9 * X[:, 1]
y = y + np.random.normal(0, 0.05, num_variants)


def predict(parameters, X):

    bias = parameters[0]
    w1 = parameters[1]
    w2 = parameters[2]

    predictions = bias + w1 * X[:, 0] + w2 * X[:, 1]

    return predictions


def fitness(parameters):

    predicted = predict(parameters, X)

    error = np.mean((y - predicted) ** 2)

    return error


grid_size = 4
N = grid_size * grid_size

iterations = 100
lower_bound = -2
upper_bound = 2

cells = np.random.uniform(
    lower_bound,
    upper_bound,
    (grid_size, grid_size, 3)
)

best_cell = None
best_error = float('inf')

for i in range(grid_size):
    for j in range(grid_size):

        error = fitness(cells[i, j])

        if error < best_error:
            best_error = error
            best_cell = cells[i, j].copy()


for iteration in range(iterations):

    new_cells = cells.copy()

    mutation = 0.2 * (1 - iteration / iterations)

    for i in range(grid_size):
        for j in range(grid_size):

            neighbors = []

            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:

                    if di == 0 and dj == 0:
                        continue

                    ni = (i + di) % grid_size
                    nj = (j + dj) % grid_size

                    neighbors.append(cells[ni, nj])

            neighbor_best = min(neighbors, key=fitness)

            new_position = cells[i, j] + 0.5 * (
                neighbor_best - cells[i, j]
            )

            random_change = np.random.uniform(
                -mutation, mutation, 3
            )

            new_position = new_position + random_change

            new_position = np.clip(
                new_position,
                lower_bound,
                upper_bound
            )

            new_cells[i, j] = new_position

    cells = new_cells

    for i in range(grid_size):
        for j in range(grid_size):

            error = fitness(cells[i, j])

            if error < best_error:
                best_error = error
                best_cell = cells[i, j].copy()

    cells[0, 0] = best_cell.copy()


predicted_scores = predict(best_cell, X)

print("Optimized Model Parameters")
print("Bias:", round(best_cell[0], 4))
print("Weight 1:", round(best_cell[1], 4))
print("Weight 2:", round(best_cell[2], 4))

print("\nMinimum Prediction Error (MSE):",
      round(best_error, 6))

print("\nFirst 10 Variant Effect Predictions")

for i in range(10):
    print(
        "Actual:", round(y[i], 4),
        "Predicted:", round(predicted_scores[i], 4)
    )
