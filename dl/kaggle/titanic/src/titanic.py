from pathlib import Path
import pandas as pd
import torch

DATA_DIR = Path.cwd().parent / "data"

train = pd.read_csv(DATA_DIR / "titanic_train.csv")
test = pd.read_csv(DATA_DIR / "titanic_test.csv")

features = ["Age", "Sex", "Fare", "Pclass", "Embarked"]

X = train[features].copy()
y = train["Survived"].copy()

X_test = test[features].copy()

age_median = X["Age"].median()
fare_median = X["Fare"].median()
embarked_mode = X["Embarked"].mode()[0]

X["Age"] = X["Age"].fillna(age_median)
X_test["Age"] = X_test["Age"].fillna(age_median)

X["Fare"] = X["Fare"].fillna(fare_median)
X_test["Fare"] = X_test["Fare"].fillna(fare_median)

X["Embarked"] = X["Embarked"].fillna(embarked_mode)
X_test["Embarked"] = X_test["Embarked"].fillna(embarked_mode)

categorical_cols = ["Sex", "Pclass", "Embarked"]

X_train_encoded = pd.get_dummies(
    X,
    columns=categorical_cols,
    drop_first=False
)

X_test_encoded = pd.get_dummies(
    X_test,
    columns=categorical_cols,
    drop_first=False
)

X_train_encoded, X_test_encoded = X_train_encoded.align(
    X_test_encoded,
    join="left",
    axis=1,
    fill_value=0
)

X_train_encoded.head()

numeric_cols = ["Age", "Fare"]

means = X_train_encoded[numeric_cols].mean()
stds = X_train_encoded[numeric_cols].std()

X_train_encoded[numeric_cols] = (
    X_train_encoded[numeric_cols] - means
) / stds

X_test_encoded[numeric_cols] = (
    X_test_encoded[numeric_cols] - means
) / stds

X_tensor = torch.tensor(
    X_train_encoded.values,
    dtype=torch.float32
)

y_tensor = torch.tensor(
    y.values,
    dtype=torch.float32
).view(-1, 1)

X_test_tensor = torch.tensor(
    X_test_encoded.values,
    dtype=torch.float32
)

X_tensor.shape, y_tensor.shape, X_test_tensor.shape

torch.manual_seed(42)

n_samples = X_tensor.shape[0]
indices = torch.randperm(n_samples)

valid_size = int(0.2 * n_samples)

valid_indices = indices[:valid_size]
train_indices = indices[valid_size:]

X_train = X_tensor[train_indices]
y_train = y_tensor[train_indices]

X_valid = X_tensor[valid_indices]
y_valid = y_tensor[valid_indices]

X_train.shape, X_valid.shape

train_dataset = TensorDataset(X_train, y_train)
valid_dataset = TensorDataset(X_valid, y_valid)

train_loader = DataLoader(
    train_dataset,
    batch_size=32,
    shuffle=True
)

valid_loader = DataLoader(
    valid_dataset,
    batch_size=64,
    shuffle=False
)

input_dim = X_tensor.shape[1]

model = nn.Sequential(
    nn.Linear(input_dim, 1)
)

criterion = nn.BCEWithLogitsLoss()

optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

def train_one_epoch(model, loader, criterion, optimizer):
    model.train()
    total_loss = 0.0

    for X_batch, y_batch in loader:
        logits = model(X_batch)
        loss = criterion(logits, y_batch)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        total_loss += loss.item() * X_batch.size(0)

    avg_loss = total_loss / len(loader.dataset)
    return avg_loss

def evaluate(model, loader, criterion):
    model.eval()
    total_loss = 0.0
    correct = 0
    total = 0

    with torch.no_grad():
        for X_batch, y_batch in loader:
            logits = model(X_batch)
            loss = criterion(logits, y_batch)

            probs = torch.sigmoid(logits)
            preds = (probs >= 0.5).float()

            correct += (preds == y_batch).sum().item()
            total += y_batch.size(0)

            total_loss += loss.item() * X_batch.size(0)

    avg_loss = total_loss / len(loader.dataset)
    accuracy = correct / total

    return avg_loss, accuracy

num_epochs = 100

for epoch in range(1, num_epochs + 1):
    train_loss = train_one_epoch(
        model,
        train_loader,
        criterion,
        optimizer
    )

    valid_loss, valid_acc = evaluate(
        model,
        valid_loader,
        criterion
    )

    if epoch % 10 == 0:
        print(
            f"Epoch {epoch:03d} | "
            f"train_loss={train_loss:.4f} | "
            f"valid_loss={valid_loss:.4f} | "
            f"valid_acc={valid_acc:.4f}"
        )